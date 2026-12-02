"""Verify an original GitHub proof stream without installing or running a SAT solver."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen
from zipfile import ZipFile
import gzip
import io
import json
import subprocess

DOWNLOAD='https://github.com/gperdigao/xor-sudoku-85/releases/download/audit-v1/'
AUDIT_SHA256='9198037530f6243236d3f684efe2b6e89d551026b2994fb3067c5cf84533ef34'
STORED=['whole-49',*[f'transversal-{i}' for i in range(8)]]

def stream(name,dst):
    digest=sha256()
    with urlopen(DOWNLOAD+name,timeout=90) as raw,gzip.GzipFile(fileobj=raw) as src:
        for data in iter(lambda:src.read(1024*1024),b''):
            digest.update(data)
            dst.write(data)
    return digest.hexdigest()

def verify(job,checker):
    with urlopen(DOWNLOAD+'xor-sudoku-71-audit.zip',timeout=50) as remote:
        contents=remote.read()
    if sha256(contents).hexdigest()!=AUDIT_SHA256:
        raise ValueError('Audit ZIP digest mismatch')
    with ZipFile(io.BytesIO(contents)) as z:
        audit=json.loads(z.read('audit.json'))
    record=next(r for r in audit['jobs'] if r['job']==job)
    with TemporaryDirectory() as temp:
        formula=Path(temp)/'input.cnf'
        with formula.open('wb') as dst:
            if stream(job+'.cnf.gz',dst)!=record['formula_sha256']:
                raise ValueError('Initial formula digest mismatch')
        with subprocess.Popen([str(checker),str(formula)],stdin=subprocess.PIPE,stdout=subprocess.PIPE) as process:
            try:
                assert process.stdin and process.stdout
                with process.stdin as dst:
                    digest=stream(job+'.lrat.gz',dst)
                answer=process.stdout.read().decode('ascii').strip().split()
                code=process.wait()
            finally:
                if process.poll() is None:
                    process.kill()
                    process.wait()
        if digest!=record['raw_sha256'] or code!=0 or len(answer)!=6 or answer[0]!='VERIFIED':
            raise ValueError('Certificate verification failed')
        variables,clauses,steps,hints,empty=map(int,answer[1:])
        if clauses!=record['clauses'] or steps!=record['rup_steps'] or empty<=0:
            raise ValueError('Certificate counts differ from the original audit')
    return dict(job=job,variables=variables,initial_clauses=clauses,verified_deductions=steps,propagation_hints=hints,
                derived_empty_clauses=empty,input_sha256=record['formula_sha256'],proof_sha256=digest)

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('--case',choices=STORED,default='whole-49')
    p.add_argument('--checker',required=True,type=Path)
    a=p.parse_args()
    print(json.dumps(verify(a.case,a.checker.resolve()),indent=2))

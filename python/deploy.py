from jinja2 import Template
import yaml
from pathlib import Path
import sys
import os
import tempfile

template_src = '''//DEPLOY   JOB 'DEPLOY',CLASS=A,MSGCLASS=A,NOTIFY=&SYSUID
//*
//      EXPORT SYMLIST=*
//         SET LWZMHLQ=YINSYS.LWZM020
//      JCLLIB ORDER=(&LWZMHLQ..JCL)
//*
//ZMAKE   EXEC PROC=ISPFMAKE,
//             LWZMHLQ=&LWZMHLQ,
//             MAKEPARM='-t {{ target }}',
//             EXECLIB=&LWZMHLQ..EXEC,
//             DYNAMNBR.ZMAKE=100
//ZMAKE.LWZMINP DD *,SYMBOLS=EXECSYS
.USSHOME = {{ homedir }}
version := {{ version }}
env     := {{ env }}
envl    := {{ envl }}
srchlq  := {{ srchlq }}.{{ version }}
tgthlq  := {{ tgthlq }}
petdb   := {{ petdb }}
gitdir  := {{ gitdir }}
cicshlq := {{ cicshlq }}

{{ zmake_file }}'''

jcl_template = Template(template_src)

with open("ZMAKE/DEPLOY.zmake", "r") as file:
    zmake_file = file.read()

data = {
    "target": "DEPLOY_ALL",
    "homedir": Path.home(),
    "srchlq": f"{os.getlogin()}.PETSHOP",
    "version": "V1",
    "env": "T01",
    "envl": "t01",
    "gitdir": os.getcwd(),
    "cicshlq": "CICS63",
    "zmake_file": zmake_file
}

if len(sys.argv) > 1:
    data["target"] = sys.argv[1]
if len(sys.argv) > 2:
    data["env"] = sys.argv[2].upper()
    data["envl"] = sys.argv[2].lower()

# Deployed to YINCIC.CPSM.<ENV>.PET.* (LOADLIB in envs/<env>.yaml must
# match), packages bound with the DB2 qualifier PET<DB>,
# DB from envs/<env>.yaml: T01, D1, D2
data["tgthlq"] = f"YINCIC.CPSM.{data['env']}.PET"

with open(f"envs/{data['envl']}.yaml", "r") as envfile:
    envvalues = yaml.safe_load(envfile)
data["petdb"] = envvalues["DB"]

jcl = jcl_template.render(data)

temp = tempfile.NamedTemporaryFile()

with open(temp.name, "w") as file:
    file.write(jcl)

os.system(f"submit {temp.name}")

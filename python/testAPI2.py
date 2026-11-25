# Quick check of the petshop API.
#
# python testAPI2.py [target] [--list] [--debug]
#   Host and sign-in come from runtimeTargets.yaml (runtimeTarget.py). With
#   auth: password the token comes from the API's own /token.
import json
import runtimeTarget

from Globals import Globals
from MyRequests import MyRequests

parser = runtimeTarget.argParser("Quick check of the petshop API")
args = parser.parse_args()

target = runtimeTarget.useTarget(args, "/petshop/API/v1")

print(f"Testing against {target['name']} ({target['host']})")

runtimeTarget.signIn(target, f"{Globals.pathPrefix}/token")

def doStuff():
    respget = MyRequests.get(f"{Globals.pathPrefix}/animals")

    if (respget.status_code == 200):
        print(f"{respget.status_code} {respget.text}")
    else:
        if (respget.status_code == 401):
            print("\nNot auth")
            print(f"{respget.text}")
        else:
            raise Exception(f'status code {str(respget.status_code)} {respget.text}')

for i in range(0, 1):
    doStuff()
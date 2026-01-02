from flask import Flask,request
from flask_restful import Api,Resource
d=Flask(__name__)

from flask_cors import CORS
CORS(d)

f={
  "CSK": "Ruturaj Gaikwad",
  "DC": "Axar Patel",
  "GT": "Shubman Gill",
  "KKR": "Ajinkya Rahane",
  "LSG": "Rishabh Pant",
  "MI": "Hardik Pandya",
  "PBKS": "Shreyas Iyer",
  "RR": "Sanju Samson",
  "RCB": "Rajat Patidar",
  "SRH": "Pat Cummins"
}
api=Api(d)
class charan(Resource):
    def get(self,name):
        if name in f.keys():
            return {'team':name , 'captain':f[name]}
        return 'rey team ekkada vundhi ra'
    def put (self,name):
        y=request.get_json(silent=True) or {}
        e=y.get(name)
        if not e:
            return 'macha ur team itself not there'
        if name in f:
            f[name]=e
            return {'update team':name , 'captain':f[name]}
        return 'no team is there'

api.add_resource(charan,"/team/<string:name>")
if(__name__=='__main__'):
    d.run(debug=True,port=8000)
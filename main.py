#!/usr/bin/env python3
"""Generate cURL request starters from an OpenAPI 3 JSON document."""
import argparse,json,re,shlex,sys
from pathlib import Path
def sample(schema):
 if not isinstance(schema,dict):return "example"
 if "example" in schema:return schema["example"]
 if "default" in schema:return schema["default"]
 t=schema.get("type")
 if t=="object":return {k:sample(v) for k,v in schema.get("properties",{}).items()}
 if t=="array":return [sample(schema.get("items",{}))]
 if t=="integer":return 1
 if t=="number":return 1.0
 if t=="boolean":return True
 if t=="string":return {"email":"user@example.test","date":"2026-01-01"}.get(schema.get("format"),"example")
 return None
def operations(spec):
 if not str(spec.get("openapi","")).startswith("3."):raise ValueError("Expected an OpenAPI 3.x document")
 base=(spec.get("servers") or [{"url":"https://api.example.test"}])[0].get("url","https://api.example.test").rstrip("/")
 out=[]
 for path,item in spec.get("paths",{}).items():
  for method,op in item.items():
   if method.lower() not in ("get","post","put","patch","delete","head","options"):continue
   url=base+path
   for n in re.findall(r"{([^}]+)}",path):url=url.replace("{"+n+"}",f"<{n}>")
   headers={};query=[]
   for param in item.get("parameters",[])+op.get("parameters",[]):
    n=param.get("name","value");v=sample(param.get("schema",{}))
    if param.get("in")=="query":query.append((n,str(v)))
    elif param.get("in")=="header":headers[n]=str(v)
    elif param.get("in")=="path":url=url.replace("<"+n+">",str(v))
   if query:url+=("&" if "?" in url else "?")+"&".join(f"{k}={v}" for k,v in query)
   body=None;content=op.get("requestBody",{}).get("content",{});media=content.get("application/json")
   if media:
    body=media.get("example")
    if body is None and media.get("examples"):body=next(iter(media["examples"].values())).get("value")
    if body is None:body=sample(media.get("schema",{}))
    headers.setdefault("Content-Type","application/json")
   cmd=["curl","-X",method.upper(),url]
   for k,v in headers.items():cmd+=["-H",f"{k}: {v}"]
   if body is not None:cmd+=["--data",json.dumps(body,separators=(",",":"))]
   out.append({"method":method.upper(),"path":path,"operationId":op.get("operationId"),"curl":shlex.join(cmd)})
 return out
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("spec");p.add_argument("--operation");p.add_argument("--json",action="store_true");a=p.parse_args()
 try:ops=operations(json.loads(Path(a.spec).read_text(encoding="utf-8")))
 except (OSError,UnicodeError,json.JSONDecodeError,ValueError) as e:print("openapi-samples:",e,file=sys.stderr);return 2
 if a.operation:ops=[x for x in ops if x["operationId"]==a.operation]
 if a.json:print(json.dumps(ops,indent=2))
 else:
  for x in ops:print(f"## {x['method']} {x['path']} ({x['operationId'] or 'unnamed'})\n{x['curl']}\n")
 return 0
if __name__=="__main__":raise SystemExit(main())

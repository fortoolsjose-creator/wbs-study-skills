import json, shutil, subprocess, os
from openpyxl import load_workbook
ck=json.load(open("/tmp/claude-0/s/445113375685/scratchpad/ib1500/extras_check.json"))
src="/home/user/wbs-study-skills/ib1500/music/IB1500-Music-Section1.xlsx"
dst="/tmp/claude-0/s/445113375685/scratchpad/ib1500/vx/test.xlsx"
os.makedirs(os.path.dirname(dst),exist_ok=True); shutil.copy(src,dst)
wb=load_workbook(dst)
s=wb["Extra 1 Validation"]
for j,b in enumerate(ck["val"]["beta"]): s.cell(17+j,10,b)          # J17:J22 as ToolPak would put them
s3=wb["Extra 3 Imputed Data"]; mi=ck["mi"]
for m,c0 in enumerate(mi["c0s"]):
    s3.cell(mi["outrow"]+7,c0+1,mi["n"])
    for j in range(6):
        s3.cell(mi["outrow"]+16+j,c0+1,mi["betas"][m][j]); s3.cell(mi["outrow"]+16+j,c0+2,mi["ses"][m][j])
wb.save(dst)
subprocess.run(["soffice","--headless","--convert-to","xlsx","--outdir",os.path.dirname(dst)+"/lo",dst],capture_output=True)
w=load_workbook(os.path.dirname(dst)+"/lo/test.xlsx",data_only=True)
v=w["Extra 1 Validation"]
print("VAL  train/test",v["AE2"].value,v["AE3"].value,"base",v["AE4"].value,"rmse",v["AE5"].value,v["AE6"].value,"R2",v["AE7"].value)
print("expected",ck["val"]["rmse_model"],ck["val"]["rmse_base"],ck["val"]["r2"],ck["val"]["base"])
b=w["Extra 2 Bootstrap"]
print("BOOT",[b[f"E{i}"].value for i in range(2,5)],[b[f"E{i}"].value for i in range(7,11)])
print("expected",ck["boot"])
p=w["Extra 3 Pooling"]
for r in range(4,10):
    print([round(p.cell(r,c).value,4) if isinstance(p.cell(r,c).value,(int,float)) else p.cell(r,c).value for c in (1,7,16,17,18,21,22)])
print("expected q",[round(x,4) for x in mi["q"]]); print("expected se",[round(x,4) for x in mi["se"]]); print("expected p",[round(x,4) for x in mi["p"]]); print("lam",[round(x,3) for x in mi["lam"]])
# any error values anywhere in extras sheets
for nm in ["Extra 1 Validation","Extra 2 Bootstrap","Extra 3 Imputed Data","Extra 3 Pooling","Extras Notes"]:
    bad=[c.coordinate for row in w[nm].iter_rows() for c in row if isinstance(c.value,str) and c.value.startswith("#")]
    print(nm,"errors:",bad[:5])

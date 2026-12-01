# Example of an AI-generated object launch point script with common problems.
# Launch point: WORKORDER, on save. Do not deploy.
from psdi.server import MXServer
from psdi.mbo import MboConstants

server = MXServer.getMXServer()
assetnum = mbo.getString("ASSETNUM")

assetSet = server.getMboSet("ASSET", server.getSystemUserInfo())
assetSet.setWhere("assetnum = '" + assetnum + "' and siteid = 'BEDFORD'")

for wo in mbo.getThisMboSet():
    meters = MXServer.getMXServer().getMboSet("ASSETMETER", mbo.getUserInfo())
    meters.setWhere("assetnum='" + wo.getString("ASSETNUM") + "'")
    wo.setValue("STATUS", "APPR", MboConstants.NOACCESSCHECK)

mbo.setValue("SITEID", "BEDFORD")
password = "Welcome1"  # secret-scan: allow (deliberate fake example)
endpoint = "https://maximo.example.com/maximo/api/os/mxasset"
service.log("Calling endpoint with apikey " + password)
mbo.getThisMboSet().save()

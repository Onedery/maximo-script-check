# Example of the same logic written to pass Script Check.
# Launch point: WORKORDER, on save.
from psdi.server import MXServer
from psdi.mbo import SqlFormat

service.log_debug("WO asset check started for " + mbo.getString("WONUM"))

server = MXServer.getMXServer()
assetSet = server.getMboSet("ASSET", mbo.getUserInfo())
try:
    sqf = SqlFormat(mbo, "assetnum = :1 and siteid = :2")
    sqf.setObject(1, "ASSET", "ASSETNUM", mbo.getString("ASSETNUM"))
    sqf.setObject(2, "ASSET", "SITEID", mbo.getString("SITEID"))
    assetSet.setWhere(sqf.format())
    if assetSet.isEmpty():
        service.log_info("No matching asset for work order " + mbo.getString("WONUM"))
finally:
    assetSet.close()

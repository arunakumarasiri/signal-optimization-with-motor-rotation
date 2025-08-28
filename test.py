import win32com.client

def labViewLogging():
    LabVIEW = win32com.client.Dispatch("Labview.Application")
    VI = LabVIEW.getvireference(r'C:\Users\SFG086\Nextcloud\02 Areas\PNA angle optimize\Example - Single Measurement.vi')
    VI._FlagAsMethod("Call")
    VI.Call()
    measurements_labView = VI.getcontrolvalue('Measurement')
    return measurements_labView

print(labViewLogging())
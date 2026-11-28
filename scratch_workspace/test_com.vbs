On Error Resume Next
Set app = CreateObject("Photoshop.Application")
If Err.Number = 0 Then
    WScript.Echo "SUCCESS: Version " & app.Version
Else
    WScript.Echo "Error: " & Err.Description & " (0x" & Hex(Err.Number) & ")"
End If

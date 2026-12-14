' VAJB install 1.0 - first install of a git copy with one double click (RULES.md P14).
' Copy as "Install <App>.vbs" next to install.pyw; nothing to change inside.
' Without Python it first installs Python with winget (comes with Windows 10/11), then starts install.pyw.
Option Explicit
Dim sh, fs, dir, rc, py
Set sh = CreateObject("WScript.Shell")
Set fs = CreateObject("Scripting.FileSystemObject")
dir = fs.GetParentFolderName(WScript.ScriptFullName)
sh.CurrentDirectory = dir

Function Has(cmd)
  Has = (sh.Run("cmd /c where " & cmd & " >nul 2>nul", 0, True) = 0)
End Function

If Has("pyw.exe") Then
  sh.Run "pyw.exe -3 """ & dir & "\install.pyw""", 1, False
  WScript.Quit
End If
If Has("pythonw.exe") Then
  sh.Run "pythonw.exe """ & dir & "\install.pyw""", 1, False
  WScript.Quit
End If

If MsgBox("Za instalaciju treba Python. Da ga instaliram sada (oko 1 minut)?", 36, "Instalacija") <> 6 Then WScript.Quit
rc = sh.Run("winget install -e --id Python.Python.3.13 --scope user --silent --accept-package-agreements --accept-source-agreements", 7, True)
' winget puts Python on PATH only for new processes: use its known place
py = sh.ExpandEnvironmentStrings("%LOCALAPPDATA%\Programs\Python\Launcher\pyw.exe")
If fs.FileExists(py) Then
  sh.Run """" & py & """ -3 """ & dir & "\install.pyw""", 1, False
  WScript.Quit
End If
py = sh.ExpandEnvironmentStrings("%LOCALAPPDATA%\Programs\Python\Python313\pythonw.exe")
If fs.FileExists(py) Then
  sh.Run """" & py & """ """ & dir & "\install.pyw""", 1, False
  WScript.Quit
End If
MsgBox "Python nije instaliran. Instaliraj ga sa python.org i pokreni instalaciju ponovo.", 16, "Instalacija"

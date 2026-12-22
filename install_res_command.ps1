$ErrorActionPreference = "Stop"

$botDirectory = [IO.Path]::GetFullPath($PSScriptRoot).TrimEnd("\")
$userPath = [Environment]::GetEnvironmentVariable("Path", "User")
$pathEntries = @(
    $userPath -split ";" |
        ForEach-Object { $_.Trim().TrimEnd("\") } |
        Where-Object { $_ }
)

if (-not ($pathEntries | Where-Object { $_ -ieq $botDirectory })) {
    $updatedPath = (@($pathEntries) + $botDirectory) -join ";"
    [Environment]::SetEnvironmentVariable("Path", $updatedPath, "User")
    Write-Output "Folder bota dodano do PATH użytkownika."
} else {
    Write-Output "Folder bota jest już w PATH użytkownika."
}

$nativeMethods = @"
using System;
using System.Runtime.InteropServices;

public static class NativeMethods {
    [DllImport("user32.dll", CharSet = CharSet.Auto)]
    public static extern IntPtr SendMessageTimeout(
        IntPtr hWnd,
        uint msg,
        UIntPtr wParam,
        string lParam,
        uint flags,
        uint timeout,
        out UIntPtr result
    );
}
"@
Add-Type -TypeDefinition $nativeMethods

[UIntPtr]$result = [UIntPtr]::Zero
[void][NativeMethods]::SendMessageTimeout(
    [IntPtr]0xffff,
    [uint32]0x001A,
    [UIntPtr]::Zero,
    "Environment",
    [uint32]2,
    [uint32]5000,
    [ref]$result
)

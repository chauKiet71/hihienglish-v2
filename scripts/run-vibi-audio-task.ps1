$ErrorActionPreference = 'Stop'
$taskName = 'HihiEnglish-Complete-Audio'
$project = 'D:\Code\HihiEnglish_v2'
$credentials = 'C:\Users\DELL\Documents\elevanlabs_vibi_pro.txt'
$statusPath = Join-Path $project 'audio-completion-status.json'

if (Test-Path -LiteralPath $statusPath) {
  $status = Get-Content -LiteralPath $statusPath -Raw | ConvertFrom-Json
  if ($status.complete -eq $true) {
    Unregister-ScheduledTask -TaskName $taskName -Confirm:$false -ErrorAction SilentlyContinue
    exit 0
  }
}

$existing = Get-CimInstance Win32_Process | Where-Object {
  $_.Name -eq 'node.exe' -and
  $_.CommandLine -match 'D:\\Code\\HihiEnglish_v2|scripts/complete-vibi-audio.mjs' -and
  $_.CommandLine -match 'complete-vibi-audio.mjs|generate-vibi-batches.mjs|generate-vibi-audio.mjs'
}
if ($existing) { exit 0 }

Set-Location -LiteralPath $project
$env:FFMPEG_PATH = 'C:\Users\DELL\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-8.1.2-full_build\bin\ffmpeg.exe'
$process = Start-Process -FilePath 'C:\Program Files\nodejs\node.exe' -ArgumentList @('scripts/complete-vibi-audio.mjs', ('"' + $credentials + '"')) -WorkingDirectory $project -WindowStyle Hidden -RedirectStandardOutput (Join-Path $project 'audio-task-output.log') -RedirectStandardError (Join-Path $project 'audio-task-error.log') -Wait -PassThru
if ($process.ExitCode -eq 0) {
  Unregister-ScheduledTask -TaskName $taskName -Confirm:$false -ErrorAction SilentlyContinue
}
exit $process.ExitCode

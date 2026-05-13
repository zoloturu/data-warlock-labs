# Path to the BPA rules JSON file
$filePath = "d:\repo\pbi-code-library\LINQ (Tabular-Editor-2-BPA-rules)\BPARules.json"

# Check if file exists
if (-not (Test-Path $filePath)) {
    Write-Host "File not found: $filePath" -ForegroundColor Red
    exit 1
}

# Read and parse JSON
$ruleJson = Get-Content -Raw -Path $filePath
$rules = ConvertFrom-Json $ruleJson

# Count rules
$ruleCount = if ($rules -is [System.Array]) { $rules.Count } else { 1 }

Write-Host "Number of BPA rules in file: $ruleCount"

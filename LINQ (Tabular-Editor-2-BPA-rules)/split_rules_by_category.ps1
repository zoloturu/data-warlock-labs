# Source BPA rules file
$sourceFile = "d:\repo\pbi-code-library\LINQ (Tabular-Editor-2-BPA-rules)\BPARules-combined.json"

# Destination folder (default: same folder as source file)
$destinationFolder = "d:\repo\pbi-code-library\LINQ (Tabular-Editor-2-BPA-rules)\by_category"

# Create destination folder if it doesn't exist
if (-not (Test-Path $destinationFolder)) {
    New-Item -ItemType Directory -Path $destinationFolder | Out-Null
    Write-Host "Created folder: $destinationFolder"
}

# Check if source file exists
if (-not (Test-Path $sourceFile)) {
    Write-Host "Source file not found: $sourceFile" -ForegroundColor Red
    exit 1
}

# Read and parse JSON
$ruleJson = Get-Content -Raw -Path $sourceFile
$rules = ConvertFrom-Json $ruleJson

# Group rules by Category
$groupedRules = $rules | Group-Object -Property Category

foreach ($group in $groupedRules) {
    # Create filename from category name (replace spaces and special chars)
    $categoryName = $group.Name -replace '[\\/:*?"<>|]', '_' -replace '\s+', '_'
    $outputFile = Join-Path $destinationFolder "$categoryName.json"
    
    # Convert group to JSON and save
    $groupJson = ConvertTo-Json $group.Group -Depth 10
    Set-Content -Path $outputFile -Value $groupJson
    
    Write-Host "Created: $outputFile ($($group.Count) rules)"
}

Write-Host "`nFinished splitting $($rules.Count) rules into $($groupedRules.Count) category files"

# Get the path to the current script
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path

# Path to the code_review folder (child of script directory)
$codeReviewDir = Join-Path $scriptDir 'code_review'

# Array to hold all rules
$allRules = @()

# Get all JSON files in code_review and process them
Get-ChildItem -Path $codeReviewDir -Filter *.json |
    ForEach-Object {
        $ruleJson = Get-Content -Raw -Path $_.FullName
        $rules = ConvertFrom-Json $ruleJson

        # Handle both single rule and array of rules
        if ($rules -is [System.Array]) {
            $allRules += $rules
        } else {
            $allRules += $rules
        }

        Write-Host "Processing file:" $_.Name
    }

# Sort rules by Severity (descending) then by ID (ascending)
$allRules = $allRules | Sort-Object -Property @{Expression = 'Name'; Descending = $false}

# Convert combined rules to JSON
$jsonCombined = ConvertTo-Json $allRules -Depth 10
if ([string]::IsNullOrEmpty($jsonCombined)) { $jsonCombined = "[]" }

# Output file path (in same folder as script)
$outputFile = Join-Path $scriptDir 'BPARules-combined.json'
Set-Content -Path $outputFile -Value $jsonCombined

Write-Host "Finished combining" $allRules.Count "rule(s) into $outputFile"

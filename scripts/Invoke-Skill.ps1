<#
.SYNOPSIS
PowerShell runner for standalone skill repository gro-budget-pacing-scaling-guardrails.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/gro-budget-pacing-scaling-guardrails'
)

$ErrorActionPreference = 'Stop'
$SkillId = '346'
$SkillSlug = 'gro-budget-pacing-scaling-guardrails'
$RepoUrl = 'https://github.com/vbc-official/gro-budget-pacing-scaling-guardrails.git'

$RequiredInputs = @(
    @{ Field = 'Current Spend & Blended MER'; Detail = 'Daily spend by channel, platform ROAS, and total Marketing Efficiency Ratio (Total Revenue / Total Ad Spend).' },
    @{ Field = 'Target Marginal CPA / ROAS'; Detail = 'Break-even and target unit economics for incremental spend.' },
    @{ Field = 'Monthly Budget Cap & Pacing'; Detail = 'Total monthly budget, days elapsed, and remaining spend.' },
    @{ Field = 'Fulfillment & Ops Capacity'; Detail = 'Inventory stock levels, warehouse throughput, or sales-team demo capacity ceiling.' }
)
$Checklist = @(
    'Scale / Hold / Cut decision matrix with exact CPA and ROAS thresholds.',
    'Daily budget pacing and Marginal ROAS tracking sheet.',
    'Automated ad-platform guardrail ruleset (alerts and spend caps).',
    'Horizontal expansion checklist (creative velocity, geos, channels).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Safe Paid Ad Budget Scaling Guardrails Without Resetting Learning'
            Category = 'Growth, Paid Ads & CRO'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}

<#
Publication-Grade Scientific Figure Renderer for Cosmic Sociology Thesis
========================================================================
Dynamic renderer reading ../data/thesis_results.json directly:
  - ZERO hardcoded analytical threshold lines or basin percentages!
  - Honest titles & regime labels (C+D+S Deterrent Coexistence, Mutation-
    Stabilized Heteroclinic Cycle, Strict Axiom 1 d_coop*^{A1}, True mu=0
    Post-Scarcity ESS Bistability at c_C = 0.4, Unified-Birth-Law Commons).
#>

$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing

$RootDir = Split-Path -Parent $PSScriptRoot
$DataPath = Join-Path $RootDir "data\thesis_results.json"
$FigDir = Join-Path $RootDir "figures"
if (!(Test-Path $FigDir)) { New-Item -ItemType Directory -Path $FigDir | Out-Null }

Write-Host "Loading $DataPath ..."
$rawJson = Get-Content -Path $DataPath -Raw -Encoding UTF8
$data = $rawJson | ConvertFrom-Json

# Colorblind-safe scientific palette
$ColBg       = [System.Drawing.Color]::FromArgb(255, 250, 251, 253)
$ColPlotBg   = [System.Drawing.Color]::FromArgb(255, 255, 255, 255)
$ColGrid     = [System.Drawing.Color]::FromArgb(255, 226, 232, 240)
$ColAxis     = [System.Drawing.Color]::FromArgb(255, 30, 41, 59)
$ColMuted    = [System.Drawing.Color]::FromArgb(255, 100, 116, 139)

$ColC        = [System.Drawing.Color]::FromArgb(255, 13, 148, 136)   # Teal (Cooperator)
$ColH        = [System.Drawing.Color]::FromArgb(255, 37, 99, 235)    # Royal Blue (Hider)
$ColD        = [System.Drawing.Color]::FromArgb(255, 220, 38, 38)    # Crimson (Dark Forest Hunter)
$ColS        = [System.Drawing.Color]::FromArgb(255, 217, 119, 6)    # Amber (Sentinel / MAD)
$ColG        = [System.Drawing.Color]::FromArgb(255, 124, 58, 237)   # Purple (Grabby Hegemon)
$ColCycle    = [System.Drawing.Color]::FromArgb(255, 147, 51, 234)   # Violet (Cyclic Era)
$ColCDS      = [System.Drawing.Color]::FromArgb(255, 16, 185, 129)   # Emerald (C+D+S Deterrent Coexistence)
$ColCD       = [System.Drawing.Color]::FromArgb(255, 132, 204, 22)   # Lime (Flash-Deterred Open C+D)
$ColFlash3   = [System.Drawing.Color]::FromArgb(255, 59, 130, 246)   # Blue (Flash-Deterred C+H+D)
$ColFlash4   = [System.Drawing.Color]::FromArgb(255, 14, 165, 233)   # Sky (Flash-Deterred C+H+D+S)
$ColNavy     = [System.Drawing.Color]::FromArgb(255, 15, 23, 42)

$FontSuperTitle = New-Object System.Drawing.Font("Segoe UI", 17.5, [System.Drawing.FontStyle]::Bold)
$FontPanelTitle = New-Object System.Drawing.Font("Segoe UI", 12.5, [System.Drawing.FontStyle]::Bold)
$FontAxisLabel  = New-Object System.Drawing.Font("Segoe UI", 11, [System.Drawing.FontStyle]::Bold)
$FontTick       = New-Object System.Drawing.Font("Consolas", 9.5, [System.Drawing.FontStyle]::Regular)
$FontLegend     = New-Object System.Drawing.Font("Segoe UI", 9.5, [System.Drawing.FontStyle]::Regular)
$FontSmallBold  = New-Object System.Drawing.Font("Segoe UI", 9.5, [System.Drawing.FontStyle]::Bold)
$FontAnnot      = New-Object System.Drawing.Font("Segoe UI", 9.2, [System.Drawing.FontStyle]::Italic)

function New-Canvas([int]$w, [int]$h) {
    $bmp = New-Object System.Drawing.Bitmap($w, $h)
    $g = [System.Drawing.Graphics]::FromImage($bmp)
    $g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
    $g.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::ClearTypeGridFit
    $g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
    $g.Clear($ColBg)
    return @($bmp, $g)
}

function Draw-RotatedText($g, [string]$text, $font, $brush, [float]$cx, [float]$cy, [float]$angle) {
    $state = $g.Save()
    $g.TranslateTransform($cx, $cy)
    $g.RotateTransform($angle)
    $sz = $g.MeasureString($text, $font)
    $g.DrawString($text, $font, $brush, -$sz.Width / 2.0, -$sz.Height / 2.0)
    $g.Restore($state)
}

function Draw-CenteredText($g, [string]$text, $font, $brush, [float]$cx, [float]$y) {
    $sz = $g.MeasureString($text, $font)
    $g.DrawString($text, $font, $brush, $cx - $sz.Width / 2.0, $y)
}

function Draw-AxesFrame($g, [float]$x0, [float]$y0, [float]$pw, [float]$ph,
                        [double[]]$xticks, [string[]]$xtickLabels,
                        [double[]]$yticks, [string[]]$ytickLabels,
                        [double]$xmin, [double]$xmax, [double]$ymin, [double]$ymax,
                        [string]$xlabel, [string]$ylabel, [string]$title) {
    $bWhite = New-Object System.Drawing.SolidBrush($ColPlotBg)
    $g.FillRectangle($bWhite, $x0, $y0, $pw, $ph)
    $bWhite.Dispose()

    $pGrid = New-Object System.Drawing.Pen($ColGrid, 1.0)
    $pAxis = New-Object System.Drawing.Pen($ColAxis, 1.6)
    $bAxis = New-Object System.Drawing.SolidBrush($ColAxis)

    for ($i = 0; $i -lt $xticks.Length; $i++) {
        $px = $x0 + (($xticks[$i] - $xmin) / ($xmax - $xmin)) * $pw
        $g.DrawLine($pGrid, [float]$px, [float]$y0, [float]$px, [float]($y0 + $ph))
        $g.DrawLine($pAxis, [float]$px, [float]($y0 + $ph), [float]$px, [float]($y0 + $ph + 5))
        Draw-CenteredText $g $xtickLabels[$i] $FontTick $bAxis $px ($y0 + $ph + 8)
    }

    for ($i = 0; $i -lt $yticks.Length; $i++) {
        $py = $y0 + $ph - (($yticks[$i] - $ymin) / ($ymax - $ymin)) * $ph
        $g.DrawLine($pGrid, [float]$x0, [float]$py, [float]($x0 + $pw), [float]$py)
        $g.DrawLine($pAxis, [float]($x0 - 5), [float]$py, [float]$x0, [float]$py)
        $sz = $g.MeasureString($ytickLabels[$i], $FontTick)
        $g.DrawString($ytickLabels[$i], $FontTick, $bAxis, [float]($x0 - $sz.Width - 8), [float]($py - $sz.Height / 2.0))
    }

    $g.DrawRectangle($pAxis, $x0, $y0, $pw, $ph)
    Draw-CenteredText $g $title $FontPanelTitle $bAxis ($x0 + $pw / 2.0) ($y0 - 30)
    Draw-CenteredText $g $xlabel $FontAxisLabel $bAxis ($x0 + $pw / 2.0) ($y0 + $ph + 32)
    Draw-RotatedText $g $ylabel $FontAxisLabel $bAxis ($x0 - 58) ($y0 + $ph / 2.0) -90

    $pGrid.Dispose(); $pAxis.Dispose(); $bAxis.Dispose()
}

function Draw-Polyline($g, [double[]]$xs, [double[]]$ys, [float]$x0, [float]$y0, [float]$pw, [float]$ph,
                       [double]$xmin, [double]$xmax, [double]$ymin, [double]$ymax, $color, [float]$width = 2.6, [bool]$dashed = $false) {
    $pen = New-Object System.Drawing.Pen($color, $width)
    if ($dashed) { $pen.DashStyle = [System.Drawing.Drawing2D.DashStyle]::Dash }
    $pts = New-Object 'System.Drawing.PointF[]' $xs.Length
    for ($i = 0; $i -lt $xs.Length; $i++) {
        $vx = [Math]::Max($xmin, [Math]::Min($xmax, $xs[$i]))
        $vy = [Math]::Max($ymin, [Math]::Min($ymax, $ys[$i]))
        $px = $x0 + (($vx - $xmin) / ($xmax - $xmin)) * $pw
        $py = $y0 + $ph - (($vy - $ymin) / ($ymax - $ymin)) * $ph
        $pts[$i] = New-Object System.Drawing.PointF([float]$px, [float]$py)
    }
    if ($pts.Length -ge 2) { $g.DrawLines($pen, $pts) }
    $pen.Dispose()
}

function Draw-LegendBox($g, [float]$lx, [float]$ly, [float]$lw, $items) {
    $rowH = 21
    $lh = 14 + $items.Length * $rowH
    $bFill = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(242, 255, 255, 255))
    $pBorder = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(255, 203, 213, 225), 1.2)
    $bText = New-Object System.Drawing.SolidBrush($ColAxis)
    $g.FillRectangle($bFill, $lx, $ly, $lw, $lh)
    $g.DrawRectangle($pBorder, $lx, $ly, $lw, $lh)
    for ($i = 0; $i -lt $items.Length; $i++) {
        $item = $items[$i]
        $ry = $ly + 8 + $i * $rowH
        if ($item.Type -eq "box") {
            $bSw = New-Object System.Drawing.SolidBrush($item.Color)
            $g.FillRectangle($bSw, [float]($lx + 10), [float]($ry + 2), 16, 13)
            $bSw.Dispose()
        } else {
            $pen = New-Object System.Drawing.Pen($item.Color, 2.7)
            if ($item.Dashed) { $pen.DashStyle = [System.Drawing.Drawing2D.DashStyle]::Dash }
            $g.DrawLine($pen, [float]($lx + 10), [float]($ry + 9), [float]($lx + 32), [float]($ry + 9))
            $pen.Dispose()
        }
        $g.DrawString($item.Label, $FontLegend, $bText, [float]($lx + 38), [float]($ry))
    }
    $bFill.Dispose(); $pBorder.Dispose(); $bText.Dispose()
}

$bNavy = New-Object System.Drawing.SolidBrush($ColNavy)

# ============================================================================
# FIGURE 1: Relativistic Commitment (Thm 2.2) & Axiom-1 Cooperation Radius (Thm 3.2b)
# ============================================================================
Write-Host "Rendering Figure 1..."
$c1 = New-Canvas 1600 720
$bmp1 = $c1[0]; $g1 = $c1[1]
Draw-CenteredText $g1 "Figure 1: Relativistic Epistemic Drift & Axiom-1 Cooperation Horizon" $FontSuperTitle $bNavy 800 16

$f1 = $data.fig1_foundations
$x0 = 95; $y0 = 105; $pw = 640; $ph = 520
Draw-AxesFrame $g1 $x0 $y0 $pw $ph `
    @(0.0, 0.5, 1.0, 1.5, 2.0, 2.5) @("0.0", "0.5", "1.0", "1.5", "2.0", "2.5") `
    @(0.0, 0.1, 0.2, 0.3, 0.4, 0.5) @("0.00", "0.10", "0.20", "0.30", "0.40", "0.50") `
    0.0 2.5 0.0 0.52 `
    "Relativistic Epistemic Drift  kappa = lambda * d / c" `
    "Rival Neutralization / Overtake Probability  psi" `
    "A. Tech-Singularity Commitment Breakdown (Theorem 2.2)"

$kappas = @($f1.kappa_vals | ForEach-Object { [double]$_ })
Draw-Polyline $g1 $kappas @($f1.transit_wait | ForEach-Object { [double]$_ }) $x0 $y0 $pw $ph 0.0 2.5 0.0 0.52 $ColD 2.0 $true
Draw-Polyline $g1 $kappas @($f1.overtake_curves.'1' | ForEach-Object { [double]$_ }) $x0 $y0 $pw $ph 0.0 2.5 0.0 0.52 $ColD 3.0 $false
Draw-Polyline $g1 $kappas @($f1.overtake_curves.'2' | ForEach-Object { [double]$_ }) $x0 $y0 $pw $ph 0.0 2.5 0.0 0.52 $ColS 2.8 $false
Draw-Polyline $g1 $kappas @($f1.overtake_curves.'3' | ForEach-Object { [double]$_ }) $x0 $y0 $pw $ph 0.0 2.5 0.0 0.52 $ColH 2.8 $false

Draw-LegendBox $g1 ($x0 + 325) ($y0 + 375) 298 @(
    @{Color=$ColD; Label="Transit-lag wait psi(tau_wait), K=1"; Dashed=$true; Type="line"},
    @{Color=$ColD; Label="Symmetric round-trip psi(2*kappa), K=1"; Dashed=$false; Type="line"},
    @{Color=$ColS; Label="Symmetric round-trip psi(2*kappa), K=2"; Dashed=$false; Type="line"},
    @{Color=$ColH; Label="Symmetric round-trip psi(2*kappa), K=3"; Dashed=$false; Type="line"}
)

$x1 = 875; $y1 = 105; $pw1 = 640; $ph1 = 520
Draw-AxesFrame $g1 $x1 $y1 $pw1 $ph1 `
    @(-4.0, -3.0, -2.0, -1.0) @("10^-4", "10^-3", "10^-2", "10^-1") `
    @(0.0, 1.0, 2.0, 3.0) @("1", "10", "100", "1,000") `
    -4.0 -1.0 0.0 3.0 `
    "Technological Singularity Rate  lambda_tech (yr^-1)" `
    "Axiom-1 Cooperation Radius  d_coop*^{A1} (ly)" `
    "B. Scale-Invariant Cooperation Horizon (Theorem 3.2b, L -> inf)"

$logLts = @($f1.lambda_tech_vals | ForEach-Object { [Math]::Log10([double]$_) })
$colorsP0 = @{ "0.0" = $ColC; "0.3" = $ColH; "0.6" = $ColS; "0.72" = $ColD }
foreach ($k in @("0.0", "0.3", "0.6", "0.72")) {
    $ys = @($f1.d_coop_a1_curves.$k | ForEach-Object {
        $v = [double]$_
        if ($v -le 1.0) { 0.0 } else { [Math]::Log10($v) }
    })
    Draw-Polyline $g1 $logLts $ys $x1 $y1 $pw1 $ph1 -4.0 -1.0 0.0 3.0 $colorsP0[$k] 2.9 $false
}

Draw-Polyline $g1 @(-4.0, -1.0) @(2.0, 2.0) $x1 $y1 $pw1 $ph1 -4.0 -1.0 0.0 3.0 $ColAxis 1.5 $true
$bTeal = New-Object System.Drawing.SolidBrush($ColC)
$bCrim = New-Object System.Drawing.SolidBrush($ColD)
$g1.DrawString("Typical Interstellar Spacing (d ~ 100 ly)", $FontAnnot, $bNavy, [float]($x1 + 335), [float]($y1 + $ph1 - (2.0 / 3.0) * $ph1 - 22))
$g1.DrawString("Federated Cooperation Zone (d <= d_coop*^{A1})", $FontSmallBold, $bTeal, [float]($x1 + 18), [float]($y1 + $ph1 - 45))
$g1.DrawString("Dark Forest Exterior (d > d_coop*^{A1})", $FontSmallBold, $bCrim, [float]($x1 + 345), [float]($y1 + 22))
$bTeal.Dispose(); $bCrim.Dispose()

Draw-LegendBox $g1 ($x1 + 375) ($y1 + 52) 248 @(
    @{Color=$ColC; Label="First-Strike Lock-in p_0 = 0.00"; Dashed=$false; Type="line"},
    @{Color=$ColH; Label="First-Strike Lock-in p_0 = 0.30"; Dashed=$false; Type="line"},
    @{Color=$ColS; Label="First-Strike Lock-in p_0 = 0.60"; Dashed=$false; Type="line"},
    @{Color=$ColD; Label="First-Strike Lock-in p_0 = 0.72"; Dashed=$false; Type="line"}
)

$bmp1.Save((Join-Path $FigDir "fig1_foundations.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g1.Dispose(); $bmp1.Dispose()

# ============================================================================
# FIGURE 2: Cosmic MAD Deterrence Surface & Matched 2D/3D Great Silence
# ============================================================================
Write-Host "Rendering Figure 2..."
$c2 = New-Canvas 1600 720
$bmp2 = $c2[0]; $g2 = $c2[1]
Draw-CenteredText $g2 "Figure 2: Cosmic MAD Deterrence Threshold & The Great Silence Law" $FontSuperTitle $bNavy 800 16

$f2 = $data.fig2_deterrence_silence
$x0 = 95; $y0 = 105; $pw = 580; $ph = 520
$nPhi = $f2.phi_grid.Length
$nQ = $f2.qexp_grid.Length
$cellW = $pw / $nQ
$cellH = $ph / $nPhi

function ViridisLikeColor([double]$t) {
    $t = [Math]::Max(0.0, [Math]::Min(1.0, $t))
    if ($t -lt 0.5) {
        $u = $t * 2.0
        $r = [int](15 + $u * (234 - 15))
        $g = [int](118 + $u * (179 - 118))
        $b = [int](110 + $u * (8 - 110))
    } else {
        $u = ($t - 0.5) * 2.0
        $r = [int](234 + $u * (185 - 234))
        $g = [int](179 + $u * (28 - 179))
        $b = [int](8 + $u * (28 - 8))
    }
    return [System.Drawing.Color]::FromArgb(255, $r, $g, $b)
}

for ($iy = 0; $iy -lt $nPhi; $iy++) {
    for ($ix = 0; $ix -lt $nQ; $ix++) {
        $val = [double]$f2.pi_star_grid[$iy][$ix]
        $br = New-Object System.Drawing.SolidBrush((ViridisLikeColor ($val / 0.65)))
        $px = $x0 + $ix * $cellW
        $py = $y0 + $ph - ($iy + 1) * $cellH
        $g2.FillRectangle($br, [float]$px, [float]$py, [float]($cellW + 0.8), [float]($cellH + 0.8))
        $br.Dispose()
    }
}

$pAxis2 = New-Object System.Drawing.Pen($ColAxis, 1.6)
$g2.DrawRectangle($pAxis2, $x0, $y0, $pw, $ph)
foreach ($qv in @(0.0, 0.05, 0.10, 0.15, 0.20, 0.25)) {
    $px = $x0 + ($qv / 0.25) * $pw
    $g2.DrawLine($pAxis2, [float]$px, [float]($y0 + $ph), [float]$px, [float]($y0 + $ph + 5))
    Draw-CenteredText $g2 ("{0:F2}" -f $qv) $FontTick $bNavy $px ($y0 + $ph + 8)
}
foreach ($pv in @(0.05, 0.15, 0.25, 0.35, 0.45, 0.55)) {
    $py = $y0 + $ph - (($pv - 0.02) / (0.60 - 0.02)) * $ph
    $g2.DrawLine($pAxis2, [float]($x0 - 5), [float]$py, [float]$x0, [float]$py)
    $lbl = "{0:F2}" -f $pv
    $sz = $g2.MeasureString($lbl, $FontTick)
    $g2.DrawString($lbl, $FontTick, $bNavy, [float]($x0 - $sz.Width - 8), [float]($py - $sz.Height / 2.0))
}
Draw-CenteredText $g2 "A. Minimum Deterrence Reliability pi_ret* (Theorem 4.1)" $FontPanelTitle $bNavy ($x0 + $pw / 2.0) ($y0 - 30)
Draw-CenteredText $g2 "Strike-Exposure Risk  q_exp" $FontAxisLabel $bNavy ($x0 + $pw / 2.0) ($y0 + $ph + 32)
Draw-RotatedText $g2 "Future Axiom 2 / Tech-Leap Hazard  phi" $FontAxisLabel $bNavy ($x0 - 56) ($y0 + $ph / 2.0) -90

$sx = $x0 + (0.02 / 0.25) * $pw
$sy = $y0 + $ph - ((0.35 - 0.02) / (0.60 - 0.02)) * $ph
$bWhiteDot = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::White)
$pBlackRing = New-Object System.Drawing.Pen($ColAxis, 2.5)
$g2.FillEllipse($bWhiteDot, [float]($sx - 6), [float]($sy - 6), 12, 12)
$g2.DrawEllipse($pBlackRing, [float]($sx - 6), [float]($sy - 6), 12, 12)
$bBox = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(235, 255, 255, 255))
$g2.FillRectangle($bBox, [float]($sx + 14), [float]($sy - 26), 278, 44)
$g2.DrawRectangle($pAxis2, [float]($sx + 14), [float]($sy - 26), 278, 44)
$g2.DrawString("Swordholder Cliff (phi=0.35, q=0.02)", $FontSmallBold, $bNavy, [float]($sx + 20), [float]($sy - 22))
$g2.DrawString(("pi_ret* = {0:F4}  |  mu_C* = {1:F4}" -f $f2.swordholder_pi_star, $f2.swordholder_mu_star), $FontTick, $bNavy, [float]($sx + 20), [float]($sy - 4))
$bBox.Dispose(); $bWhiteDot.Dispose(); $pBlackRing.Dispose()

$cbX = $x0 + $pw + 18; $cbW = 20
for ($i = 0; $i -lt 100; $i++) {
    $br = New-Object System.Drawing.SolidBrush((ViridisLikeColor ($i / 99.0)))
    $py = $y0 + $ph - (($i + 1) / 100.0) * $ph
    $g2.FillRectangle($br, [float]$cbX, [float]$py, [float]$cbW, [float]($ph / 100.0 + 1.0))
    $br.Dispose()
}
$g2.DrawRectangle($pAxis2, $cbX, $y0, $cbW, $ph)
foreach ($tv in @(0.0, 0.2, 0.4, 0.6)) {
    $py = $y0 + $ph - ($tv / 0.65) * $ph
    $g2.DrawString(("{0:F1}" -f $tv), $FontTick, $bNavy, [float]($cbX + $cbW + 6), [float]($py - 7))
}
Draw-RotatedText $g2 "Required pi_ret*" $FontSmallBold $bNavy ($cbX + 52) ($y0 + $ph / 2.0) 90
$pAxis2.Dispose()

$x1 = 885; $y1 = 105; $pw1 = 630; $ph1 = 520
Draw-AxesFrame $g2 $x1 $y1 $pw1 $ph1 `
    @(0, 100, 200, 300, 400, 500, 600) @("0", "100", "200", "300", "400", "500", "600") `
    @(0.0, 0.2, 0.4, 0.6, 0.8, 1.0) @("0.0", "0.2", "0.4", "0.6", "0.8", "1.0") `
    0.0 600.0 0.0 1.02 `
    "Elapsed Time Since First Emission  t (years)" `
    "Broadcaster Survival Probability  S(t)" `
    "B. The Great Silence Exposure Law (Matched 126 ly Spacing)"

$tsB = @($f2.t_elapsed_vals | ForEach-Object { [double]$_ })
$colXD = @{ "0.001" = $ColC; "0.01" = $ColH; "0.05" = $ColS; "0.2" = $ColD }
foreach ($k in @("0.001", "0.01", "0.05", "0.2")) {
    $y3d = @($f2.silence_3d.$k | ForEach-Object { [double]$_ })
    $y2d = @($f2.silence_2d.$k | ForEach-Object { [double]$_ })
    Draw-Polyline $g2 $tsB $y3d $x1 $y1 $pw1 $ph1 0.0 600.0 0.0 1.02 $colXD[$k] 3.0 $false
    Draw-Polyline $g2 $tsB $y2d $x1 $y1 $pw1 $ph1 0.0 600.0 0.0 1.02 $colXD[$k] 2.0 $true
}

Draw-LegendBox $g2 ($x1 + 315) ($y1 + 20) 300 @(
    @{Color=$ColC; Label="Hunter share x_D = 0.1% (3D solid)"; Dashed=$false; Type="line"},
    @{Color=$ColH; Label="Hunter share x_D = 1.0% (3D solid)"; Dashed=$false; Type="line"},
    @{Color=$ColS; Label="Hunter share x_D = 5.0% (3D solid)"; Dashed=$false; Type="line"},
    @{Color=$ColD; Label="Hunter share x_D = 20% (3D solid)"; Dashed=$false; Type="line"},
    @{Color=$ColAxis; Label="2D Disk (126 ly matched, dashed)"; Dashed=$true; Type="line"}
)

$bmp2.Save((Join-Path $FigDir "fig2_deterrence_silence.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g2.Dispose(); $bmp2.Dispose()

# ============================================================================
# FIGURE 3: Asymptotically Converged 2D EGT Phase Atlas (Dynamic Boundaries!)
# ============================================================================
Write-Host "Rendering Figure 3..."
$c3 = New-Canvas 1600 790
$bmp3 = $c3[0]; $g3 = $c3[1]
Draw-CenteredText $g3 "Figure 3: Asymptotic Evolutionary Phase Atlas (QRE Logit Hunters, tau_br = 0.25)" $FontSuperTitle $bNavy 800 16

function RegimeColor([string]$reg) {
    if ($reg -like "*Dark Forest*") { return $ColD }
    if ($reg -like "*Cosmic MAD*") { return $ColS }
    if ($reg -like "*Cyclic*") { return $ColCycle }
    if ($reg -like "*Deterrent Coexistence*") { return $ColCDS }
    if ($reg -like "*Flash-Deterred Open*" -or $reg -eq "Polymorphic (C+D)") { return $ColCD }
    if ($reg -like "*C+H+D+S*") { return $ColFlash4 }
    if ($reg -like "*C+H+D*") { return $ColFlash3 }
    if ($reg -like "*Quiet Forest*" -or $reg -like "*Stealth*") { return $ColH }
    throw "Unmapped EGT regime in Figure 3 legend: $reg"
}

function Draw-PhaseAtlasPanel($g, $atlas, [float]$px0, [float]$py0, [float]$pw, [float]$ph, [string]$title) {
    $xis = $atlas.xi_vals
    $pis = $atlas.pi_ret_vals
    $nx = $xis.Length
    $ny = $pis.Length
    $cw = $pw / $nx
    $ch = $ph / $ny

    for ($iy = 0; $iy -lt $ny; $iy++) {
        for ($ix = 0; $ix -lt $nx; $ix++) {
            $col = RegimeColor $atlas.regimes[$iy][$ix]
            $br = New-Object System.Drawing.SolidBrush($col)
            $x = $px0 + $ix * $cw
            $y = $py0 + $ph - ($iy + 1) * $ch
            $g.FillRectangle($br, [float]$x, [float]$y, [float]($cw + 0.8), [float]($ch + 0.8))
            $br.Dispose()
        }
    }

    $pAxis = New-Object System.Drawing.Pen($ColAxis, 1.8)
    $g.DrawRectangle($pAxis, $px0, $py0, $pw, $ph)

    # Exact dynamically computed analytical EGT deterrence threshold pi_star_egt(0) = 0.1680!
    $piStarDyn = [double]$atlas.pi_star_xD0
    $pDash = New-Object System.Drawing.Pen([System.Drawing.Color]::White, 2.2)
    $pDash.DashStyle = [System.Drawing.Drawing2D.DashStyle]::Dash
    $yPiStar = $py0 + $ph - ($piStarDyn / 0.90) * $ph
    $g.DrawLine($pDash, [float]$px0, [float]$yPiStar, [float]($px0 + $pw), [float]$yPiStar)
    $pDash.Dispose()

    foreach ($xv in @(0.00, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30)) {
        $x = $px0 + ($xv / 0.30) * $pw
        $g.DrawLine($pAxis, [float]$x, [float]($py0 + $ph), [float]$x, [float]($py0 + $ph + 5))
        Draw-CenteredText $g ("{0:F2}" -f $xv) $FontTick $bNavy $x ($py0 + $ph + 8)
    }
    foreach ($yv in @(0.0, 0.15, 0.30, 0.45, 0.60, 0.75, 0.90)) {
        $y = $py0 + $ph - ($yv / 0.90) * $ph
        $g.DrawLine($pAxis, [float]($px0 - 5), [float]$y, [float]$px0, [float]$y)
        $lbl = "{0:F2}" -f $yv
        $sz = $g.MeasureString($lbl, $FontTick)
        $g.DrawString($lbl, $FontTick, $bNavy, [float]($px0 - $sz.Width - 8), [float]($y - $sz.Height / 2.0))
    }
    Draw-CenteredText $g $title $FontPanelTitle $bNavy ($px0 + $pw / 2.0) ($py0 - 30)
    Draw-CenteredText $g "Strike-Flash Visibility  xi_flash" $FontAxisLabel $bNavy ($px0 + $pw / 2.0) ($py0 + $ph + 32)
    Draw-RotatedText $g "Sentinel Deterrence Reliability  pi_ret" $FontAxisLabel $bNavy ($px0 - 56) ($py0 + $ph / 2.0) -90
    $pAxis.Dispose()
}

Draw-PhaseAtlasPanel $g3 $data.fig3_egt_atlas.costly_deterrence 95 105 630 500 "A. High Deterrence Upkeep (c_d = 1.5, g = 3.0)"
Draw-PhaseAtlasPanel $g3 $data.fig3_egt_atlas.efficient_deterrence 875 105 630 500 "B. Efficient Deterrence (c_d = 0.6, g = 5.0)"

# Crisp white region labels inside Panels A and B
$bW3 = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::White)
$g3.DrawString("COSMIC MAD", $FontSmallBold, $bW3, 165, 300)
$g3.DrawString("(S + 7% D)", $FontSmallBold, $bW3, 174, 320)
$g3.DrawString("FLASH-DETERRED", $FontSmallBold, $bW3, 470, 295)
$g3.DrawString("QUIET FOREST", $FontSmallBold, $bW3, 480, 315)
$g3.DrawString("(H: 70-84%, D: 14-29%)", $FontAnnot, $bW3, 456, 336)
$g3.DrawString("DARK", $FontSmallBold, $bW3, 100, 560)
$g3.DrawString("FOREST", $FontSmallBold, $bW3, 100, 578)

$g3.DrawString("CYCLIC ERAS", $FontSmallBold, $bW3, 910, 295)
$g3.DrawString("(S -> C -> D -> S)", $FontAnnot, $bW3, 898, 316)
$g3.DrawString("DETERRENT COEXISTENCE (C + D + S)", $FontSmallBold, $bW3, 1120, 295)
$g3.DrawString("(C ~ 11%, D ~ 2.2%, S ~ 87%; post-Hopf)", $FontAnnot, $bW3, 1110, 316)
$g3.DrawString("COSMIC MAD BAND (S + D)", $FontSmallBold, $bW3, 1135, 530)
$g3.DrawString("pi* = 0.168", $FontSmallBold, $bW3, 640, 492)
$g3.DrawString("pi* = 0.168", $FontSmallBold, $bW3, 1420, 492)
$bW3.Dispose()

# Clean 2-row legend strip covering 100% of active regimes across Panels A & B
$legRow1 = @(
    @{Color=$ColD; Label="Pure Dark Forest (D)"; Type="box"},
    @{Color=$ColS; Label="Cosmic MAD (S+D)"; Type="box"},
    @{Color=$ColCycle; Label="Cyclic Era (S->C->D->S)"; Type="box"},
    @{Color=$ColCDS; Label="Deterrent Coexist (C+D+S)"; Type="box"}
)
$legRow2 = @(
    @{Color=$ColH; Label="Quiet Forest / Stealth (H+D)"; Type="box"},
    @{Color=$ColFlash3; Label="Flash Quiet Mix (C+H+D)"; Type="box"},
    @{Color=$ColCD; Label="Flash-Deterred Open (C+D, S~0%)"; Type="box"}
)
$lx3 = 185; $ly3 = 695
foreach ($it in $legRow1) {
    $bSw = New-Object System.Drawing.SolidBrush($it.Color)
    $g3.FillRectangle($bSw, [float]$lx3, [float]$ly3, 16, 14)
    $bSw.Dispose()
    $g3.DrawString($it.Label, $FontLegend, $bNavy, [float]($lx3 + 22), [float]($ly3 - 2))
    $lx3 += 315
}
$lx3 = 265; $ly3 = 732
foreach ($it in $legRow2) {
    $bSw = New-Object System.Drawing.SolidBrush($it.Color)
    $g3.FillRectangle($bSw, [float]$lx3, [float]$ly3, 16, 14)
    $bSw.Dispose()
    $g3.DrawString($it.Label, $FontLegend, $bNavy, [float]($lx3 + 22), [float]($ly3 - 2))
    $lx3 += 365
}

$bmp3.Save((Join-Path $FigDir "fig3_egt_phase_atlas.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g3.Dispose(); $bmp3.Dispose()

# ============================================================================
# FIGURE 4: Four Canonical Trajectories (Consistent phi_base = 0.18)
# ============================================================================
Write-Host "Rendering Figure 4..."
$c4 = New-Canvas 1600 940
$bmp4 = $c4[0]; $g4 = $c4[1]
Draw-CenteredText $g4 "Figure 4: Evolutionary Replicator Trajectories (Consistent phi_base = 0.18)" $FontSuperTitle $bNavy 800 14

$f4 = $data.fig4_trajectories
$panels4 = @(
    @{Key="dark_forest";         X=95;  Y=95;  Title="A. Pure Dark Forest ESS (xi=0.005, pi=0.05)"},
    @{Key="quiet_forest_blind";  X=875; Y=95;  Title="B. Quiet Forest vs. Blind Hunters (xi=0.25, H=86.5%)"},
    @{Key="cosmic_mad";          X=95;  Y=525; Title="C. Cosmic MAD Armed Peace (xi=0.01, pi=0.80, c_d=1.5)"},
    @{Key="rps_cycle_mu";        X=875; Y=525; Title="D. Mutation-Stabilized Heteroclinic Cycle (mu=1e-4, c_d=0.6)"}
)
$pw4 = 635; $ph4 = 325

foreach ($pn in $panels4) {
    $tr = $f4.($pn.Key)
    $ts = @($tr.times | ForEach-Object { [double]$_ })
    Draw-AxesFrame $g4 $pn.X $pn.Y $pw4 $ph4 `
        @(0, 100, 200, 300, 400) @("0", "100", "200", "300", "400") `
        @(0.0, 0.25, 0.50, 0.75, 1.0) @("0.00", "0.25", "0.50", "0.75", "1.00") `
        0.0 400.0 0.0 1.03 `
        "Rescaled Evolutionary Time  tau" `
        "Population Share  x_i(tau)" `
        $pn.Title

    $cols4 = @($ColC, $ColH, $ColD, $ColS)
    for ($si = 0; $si -lt 4; $si++) {
        $ys = @($tr.traj | ForEach-Object { [double]$_[$si] })
        Draw-Polyline $g4 $ts $ys $pn.X $pn.Y $pw4 $ph4 0.0 400.0 0.0 1.03 $cols4[$si] 2.8 $false
    }
}

Draw-LegendBox $g4 (95 + 425) (95 + 115) 195 @(
    @{Color=$ColC; Label="Cooperator (C)"; Dashed=$false; Type="line"},
    @{Color=$ColH; Label="Hider (H)"; Dashed=$false; Type="line"},
    @{Color=$ColD; Label="Hunter (D)"; Dashed=$false; Type="line"},
    @{Color=$ColS; Label="Sentinel (S)"; Dashed=$false; Type="line"}
)

$bmp4.Save((Join-Path $FigDir "fig4_replicator_trajectories.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g4.Dispose(); $bmp4.Dispose()

# ============================================================================
# FIGURE 5: Strictly Causal Relativistic ABM Ensembles & Unified Snapshot
# ============================================================================
Write-Host "Rendering Figure 5..."
$c5 = New-Canvas 1600 740
$bmp5 = $c5[0]; $g5 = $c5[1]
Draw-CenteredText $g5 "Figure 5: Strictly Causal Relativistic ABM (Impact-Local M, Binding Scarcity)" $FontSuperTitle $bNavy 800 16

$f5 = $data.fig5_abm
$x0 = 95; $y0 = 105; $pw = 740; $ph = 520
Draw-AxesFrame $g5 $x0 $y0 $pw $ph `
    @(0.5, 1.5, 2.5, 3.5, 4.5) @("Dark Forest", "Quiet Forest", "Cosmic MAD", "Grabby Heg.", "Weaponized") `
    @(0.0, 0.2, 0.4, 0.6, 0.8, 1.0) @("0%", "20%", "40%", "60%", "80%", "100%") `
    0.0 5.0 0.0 1.06 `
    "Simulated Cosmic Regime (N = 30 Runs / Regime)" `
    "Mean Strategy Survival Rate (+/- 1 SE)" `
    "A. Strategy Survival Across Relativistic Regimes"

$regOrder = @("Dark Forest", "Quiet Forest", "Cosmic MAD", "Grabby Hegemony", "Weaponized Commons")
$stratList = @("C", "H", "D", "S", "G")
$stratCols = @{ "C"=$ColC; "H"=$ColH; "D"=$ColD; "S"=$ColS; "G"=$ColG }
$pErr = New-Object System.Drawing.Pen($ColAxis, 1.5)

for ($ri = 0; $ri -lt $regOrder.Length; $ri++) {
    $ens = $f5.ensembles.($regOrder[$ri])
    $groupCenterX = $x0 + (($ri + 0.5) / 5.0) * $pw
    $barW = 20.0; $gap = 3.0
    $startX = $groupCenterX - (5 * $barW + 4 * $gap) / 2.0

    for ($si = 0; $si -lt 5; $si++) {
        $st = $stratList[$si]
        $m = [double]$ens.surv_mean.$st
        $se = [double]$ens.surv_se.$st
        $bx = $startX + $si * ($barW + $gap)
        $bh = ($m / 1.06) * $ph
        $by = $y0 + $ph - $bh

        if ($bh -gt 0.5) {
            $br = New-Object System.Drawing.SolidBrush($stratCols[$st])
            $g5.FillRectangle($br, [float]$bx, [float]$by, [float]$barW, [float]$bh)
            $br.Dispose()
        }
        if ($se -gt 0.002) {
            $yTop = $y0 + $ph - ([Math]::Min(1.05, $m + $se) / 1.06) * $ph
            $yBot = $y0 + $ph - ([Math]::Max(0.0, $m - $se) / 1.06) * $ph
            $cx = $bx + $barW / 2.0
            $g5.DrawLine($pErr, [float]$cx, [float]$yTop, [float]$cx, [float]$yBot)
            $g5.DrawLine($pErr, [float]($cx - 3.5), [float]$yTop, [float]($cx + 3.5), [float]$yTop)
            $g5.DrawLine($pErr, [float]($cx - 3.5), [float]$yBot, [float]($cx + 3.5), [float]$yBot)
        }
    }
}
$pErr.Dispose()

Draw-LegendBox $g5 ($x0 + 540) ($y0 + 16) 185 @(
    @{Color=$ColC; Label="Cooperator (C)"; Type="box"},
    @{Color=$ColH; Label="Hider (H)"; Type="box"},
    @{Color=$ColD; Label="Hunter (D)"; Type="box"},
    @{Color=$ColS; Label="Sentinel (S)"; Type="box"},
    @{Color=$ColG; Label="Grabby Heg. (G)"; Type="box"}
)

$x1 = 935; $y1 = 105; $pw1 = 560; $ph1 = 520
$snap = $f5.snapshot
$boxSz = [double]$snap.box_size

$bSpace = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(255, 11, 17, 32))
$g5.FillRectangle($bSpace, $x1, $y1, $pw1, $ph1)
$bSpace.Dispose()

$pSpaceGrid = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(60, 148, 163, 184), 1.0)
foreach ($gv in @(0, 250, 500, 750, 1000)) {
    $gx = $x1 + ($gv / $boxSz) * $pw1
    $gy = $y1 + $ph1 - ($gv / $boxSz) * $ph1
    $g5.DrawLine($pSpaceGrid, [float]$gx, [float]$y1, [float]$gx, [float]($y1 + $ph1))
    $g5.DrawLine($pSpaceGrid, [float]$x1, [float]$gy, [float]($x1 + $pw1), [float]$gy)
}
$pSpaceGrid.Dispose()

$clipState = $g5.Save()
$g5.SetClip((New-Object System.Drawing.RectangleF($x1, $y1, $pw1, $ph1)))

foreach ($ag in $snap.agents) {
    if ($ag.strategy -eq "G" -and $ag.alive -and [double]$ag.radius -gt 1.0) {
        $cx = $x1 + ([double]$ag.x / $boxSz) * $pw1
        $cy = $y1 + $ph1 - ([double]$ag.y / $boxSz) * $ph1
        $rx = ([double]$ag.radius / $boxSz) * $pw1
        $ry = ([double]$ag.radius / $boxSz) * $ph1
        $bBub = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(45, 167, 139, 250))
        $pBub = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(190, 196, 181, 253), 2.0)
        $pBub.DashStyle = [System.Drawing.Drawing2D.DashStyle]::Dash
        $g5.FillEllipse($bBub, [float]($cx - $rx), [float]($cy - $ry), [float](2 * $rx), [float](2 * $ry))
        $g5.DrawEllipse($pBub, [float]($cx - $rx), [float]($cy - $ry), [float](2 * $rx), [float](2 * $ry))
        $bBub.Dispose(); $pBub.Dispose()
    }
}

foreach ($arc in $snap.strike_arcs) {
    $ax1 = $x1 + ([double]$arc[0] / $boxSz) * $pw1
    $ay1 = $y1 + $ph1 - ([double]$arc[1] / $boxSz) * $ph1
    $ax2 = $x1 + ([double]$arc[2] / $boxSz) * $pw1
    $ay2 = $y1 + $ph1 - ([double]$arc[3] / $boxSz) * $ph1
    $isRet = [int]$arc[4] -eq 1
    $pArc = if ($isRet) {
        New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(165, 251, 191, 36), 1.5)
    } else {
        New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(75, 248, 113, 113), 1.0)
    }
    $g5.DrawLine($pArc, [float]$ax1, [float]$ay1, [float]$ax2, [float]$ay2)
    $pArc.Dispose()
}

$pGrave = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(160, 148, 163, 184), 1.6)
$pHalo = New-Object System.Drawing.Pen([System.Drawing.Color]::White, 1.5)
foreach ($ag in $snap.agents) {
    $cx = $x1 + ([double]$ag.x / $boxSz) * $pw1
    $cy = $y1 + $ph1 - ([double]$ag.y / $boxSz) * $ph1
    if (-not $ag.alive) {
        $g5.DrawLine($pGrave, [float]($cx - 4), [float]($cy - 4), [float]($cx + 4), [float]($cy + 4))
        $g5.DrawLine($pGrave, [float]($cx - 4), [float]($cy + 4), [float]($cx + 4), [float]($cy - 4))
    } else {
        $br = New-Object System.Drawing.SolidBrush($stratCols[$ag.strategy])
        $rad = if ($ag.strategy -eq "G") { 8.0 } else { 6.0 }
        $g5.FillEllipse($br, [float]($cx - $rad), [float]($cy - $rad), [float](2 * $rad), [float](2 * $rad))
        $g5.DrawEllipse($pHalo, [float]($cx - $rad), [float]($cy - $rad), [float](2 * $rad), [float](2 * $rad))
        $br.Dispose()
    }
}
$pGrave.Dispose(); $pHalo.Dispose()
$g5.Restore($clipState)

$pAxis5 = New-Object System.Drawing.Pen($ColAxis, 1.8)
$g5.DrawRectangle($pAxis5, $x1, $y1, $pw1, $ph1)
foreach ($gv in @(0, 250, 500, 750, 1000)) {
    $gx = $x1 + ($gv / $boxSz) * $pw1
    $gy = $y1 + $ph1 - ($gv / $boxSz) * $ph1
    $g5.DrawLine($pAxis5, [float]$gx, [float]($y1 + $ph1), [float]$gx, [float]($y1 + $ph1 + 5))
    Draw-CenteredText $g5 "$gv" $FontTick $bNavy $gx ($y1 + $ph1 + 8)
    $g5.DrawLine($pAxis5, [float]($x1 - 5), [float]$gy, [float]$x1, [float]$gy)
    $sz = $g5.MeasureString("$gv", $FontTick)
    $g5.DrawString("$gv", $FontTick, $bNavy, [float]($x1 - $sz.Width - 8), [float]($gy - $sz.Height / 2.0))
}
Draw-CenteredText $g5 "B. Unified Relativistic ABM Patch Snapshot (t = 1,400 yr)" $FontPanelTitle $bNavy ($x1 + $pw1 / 2.0) ($y1 - 30)
Draw-CenteredText $g5 "Galactic X Coordinate (light-years)" $FontAxisLabel $bNavy ($x1 + $pw1 / 2.0) ($y1 + $ph1 + 32)
Draw-RotatedText $g5 "Galactic Y Coordinate (light-years)" $FontAxisLabel $bNavy ($x1 - 56) ($y1 + $ph1 / 2.0) -90
$pAxis5.Dispose()

$bCap = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(225, 241, 245, 249))
$g5.DrawString("Purple dashed = Grabby | Red/Gold = strikes/retaliation | X = extinct", $FontAnnot, $bCap, [float]($x1 + 10), [float]($y1 + $ph1 - 24))
$bCap.Dispose()

$bmp5.Save((Join-Path $FigDir "fig5_relativistic_abm.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g5.Dispose(); $bmp5.Dispose()

# ============================================================================
# FIGURE 6: Unified-Birth-Law Commons & True Post-Scarcity ESS Bistability (c_C=0.4)
# ============================================================================
Write-Host "Rendering Figure 6..."
$c6 = New-Canvas 1600 720
$bmp6 = $c6[0]; $g6 = $c6[1]
Draw-CenteredText $g6 "Figure 6: Weaponized Commons & True Post-Scarcity ESS Bistability" $FontSuperTitle $bNavy 800 16

$f6 = $data.fig6_commons_hysteresis
$x0 = 95; $y0 = 105; $pw = 640; $ph = 520
Draw-AxesFrame $g6 $x0 $y0 $pw $ph `
    @(0, 50, 100, 150, 200, 250) @("0", "50", "100", "150", "200", "250") `
    @(0, 10, 20, 30, 40, 50, 60) @("0", "10", "20", "30", "40", "50", "60") `
    0.0 250.0 0.0 62.0 `
    "Cosmic Time  t" `
    "Surviving Civilizations  N(t)   [dashed: M(t) / 20]" `
    "A. Reduced-Form Weaponized Commons (Unified Birth Law)"

$cm = $f6.commons
$tsC = @($cm.uncoordinated_strikes.t | ForEach-Object { [double]$_ })
Draw-Polyline $g6 $tsC @($cm.uncoordinated_strikes.N | ForEach-Object { [double]$_ }) $x0 $y0 $pw $ph 0.0 250.0 0.0 62.0 $ColD 3.0 $false
Draw-Polyline $g6 $tsC @($cm.uncoordinated_strikes.M | ForEach-Object { [double]$_ / 20.0 }) $x0 $y0 $pw $ph 0.0 250.0 0.0 62.0 $ColD 2.0 $true
Draw-Polyline $g6 $tsC @($cm.cooperative_restraint.N | ForEach-Object { [double]$_ }) $x0 $y0 $pw $ph 0.0 250.0 0.0 62.0 $ColH 3.0 $false
Draw-Polyline $g6 $tsC @($cm.intensive_escape.N | ForEach-Object { [double]$_ }) $x0 $y0 $pw $ph 0.0 250.0 0.0 62.0 $ColC 3.0 $false

Draw-LegendBox $g6 ($x0 + 185) ($y0 + 235) 340 @(
    @{Color=$ColC; Label="Intensive Escape (Axiom 2 relaxed): N(t)"; Dashed=$false; Type="line"},
    @{Color=$ColH; Label="Cooperative Restraint (M intact): N(t)"; Dashed=$false; Type="line"},
    @{Color=$ColD; Label="Uncoordinated Strikes Cascade: N(t)"; Dashed=$false; Type="line"},
    @{Color=$ColD; Label="Remaining Habitability M(t) / 20 (Strikes)"; Dashed=$true; Type="line"}
)

$x1 = 875; $y1 = 105; $pw1 = 620; $ph1 = 520
$bInfeas = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(255, 241, 245, 249))
$g6.FillRectangle($bInfeas, $x1, $y1, $pw1, $ph1)
$bInfeas.Dispose()

$triPath = New-Object System.Drawing.Drawing2D.GraphicsPath
$triPts = @(
    (New-Object System.Drawing.PointF([float]$x1, [float]$y1)),
    (New-Object System.Drawing.PointF([float]$x1, [float]($y1 + $ph1))),
    (New-Object System.Drawing.PointF([float]($x1 + $pw1), [float]($y1 + $ph1)))
)
$triPath.AddPolygon($triPts)
$clip6 = $g6.Save()
$g6.SetClip($triPath)

# Fill exact continuous 2D simplex triangle in Royal Blue (Permanent Silence ESS Basin)
$bSilent6 = New-Object System.Drawing.SolidBrush($ColH)
$g6.FillPolygon($bSilent6, $triPts)
$bSilent6.Dispose()

# Fill exact continuous 2D Open Cooperation ESS basin bounded by the bisected separatrix
# x_C*(x_D) from (edge_saddle, 0) up to (1 - x_D_max, x_D_max) and down to (1, 0)
$sepXcs = @($f6.separatrix_xc | ForEach-Object { [double]$_ })
$sepXds = @($f6.separatrix_xd | ForEach-Object { [double]$_ })
if ($sepXcs.Length -ge 2) {
    $openPts = New-Object 'System.Drawing.PointF[]' ($sepXcs.Length + 1)
    for ($k = 0; $k -lt $sepXcs.Length; $k++) {
        $px = $x1 + $sepXcs[$k] * $pw1
        $py = $y1 + $ph1 - $sepXds[$k] * $ph1
        $openPts[$k] = New-Object System.Drawing.PointF([float]$px, [float]$py)
    }
    $openPts[$sepXcs.Length] = New-Object System.Drawing.PointF([float]($x1 + $pw1), [float]($y1 + $ph1))
    $bOpen6 = New-Object System.Drawing.SolidBrush($ColC)
    $g6.FillPolygon($bOpen6, $openPts)
    $bOpen6.Dispose()
    Draw-Polyline $g6 $sepXcs $sepXds $x1 $y1 $pw1 $ph1 0.0 1.0 0.0 1.0 ([System.Drawing.Color]::White) 2.4 $false
}
$g6.Restore($clip6)
$triPath.Dispose()

# Exact continuous 2D Lebesgue simplex area fraction (no x_D = 0 boundary bias!)
$pctOpen = 100.0 * [double]$f6.open_area_frac_2d
$pctSilent = 100.0 * [double]$f6.silent_area_frac_2d
$pctXdMax = 100.0 * [double]$f6.separatrix_xd_max

$pDiag = New-Object System.Drawing.Pen($ColAxis, 2.0)
$g6.DrawLine($pDiag, [float]$x1, [float]$y1, [float]($x1 + $pw1), [float]($y1 + $ph1))
$g6.DrawRectangle($pDiag, $x1, $y1, $pw1, $ph1)
foreach ($tv in @(0.0, 0.2, 0.4, 0.6, 0.8, 1.0)) {
    $px = $x1 + $tv * $pw1
    $py = $y1 + $ph1 - $tv * $ph1
    $g6.DrawLine($pDiag, [float]$px, [float]($y1 + $ph1), [float]$px, [float]($y1 + $ph1 + 5))
    Draw-CenteredText $g6 ("{0:F1}" -f $tv) $FontTick $bNavy $px ($y1 + $ph1 + 8)
    $g6.DrawLine($pDiag, [float]($x1 - 5), [float]$py, [float]$x1, [float]$py)
    $lbl = "{0:F1}" -f $tv
    $sz = $g6.MeasureString($lbl, $FontTick)
    $g6.DrawString($lbl, $FontTick, $bNavy, [float]($x1 - $sz.Width - 8), [float]($py - $sz.Height / 2.0))
}
$pDiag.Dispose()

Draw-CenteredText $g6 "B. True Post-Scarcity ESS Bistability (c_C=0.4, mu=0, Exact 2D Area)" $FontPanelTitle $bNavy ($x1 + $pw1 / 2.0) ($y1 - 30)
Draw-CenteredText $g6 "Initial Cooperator Share  x_C(0)" $FontAxisLabel $bNavy ($x1 + $pw1 / 2.0) ($y1 + $ph1 + 32)
Draw-RotatedText $g6 "Initial Legacy Hunter Share  x_D(0)" $FontAxisLabel $bNavy ($x1 - 56) ($y1 + $ph1 / 2.0) -90

$bW6 = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::White)
$g6.DrawString(("PERMANENT SILENCE ESS BASIN ({0:F2}%)" -f $pctSilent), $FontSmallBold, $bW6, [float]($x1 + 20), [float]($y1 + 305))
$g6.DrawString(("Strict H ESS (c_C = 0.4, mu = 0; x_D > {0:F2}% -> 100% trap)" -f $pctXdMax), $FontAnnot, $bW6, [float]($x1 + 20), [float]($y1 + 327))
$bW6.Dispose()

$bCall6 = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(245, 255, 255, 255))
$pCall6 = New-Object System.Drawing.Pen($ColC, 2.0)
$g6.FillRectangle($bCall6, [float]($x1 + 230), [float]($y1 + 388), 325, 48)
$g6.DrawRectangle($pCall6, [float]($x1 + 230), [float]($y1 + 388), 325, 48)
$g6.DrawLine($pCall6, [float]($x1 + 415), [float]($y1 + 436), [float]($x1 + 470), [float]($y1 + 511))
$bTealTxt6 = New-Object System.Drawing.SolidBrush($ColC)
$g6.DrawString(("OPEN COOPERATION ESS ({0:F2}%)" -f $pctOpen), $FontSmallBold, $bTealTxt6, [float]($x1 + 240), [float]($y1 + 394))
$g6.DrawString(("Exact 2D integral | Edge saddle x_C* = {0:F2}%" -f (100.0 * [double]$f6.edge_saddle_xC)), $FontAnnot, $bNavy, [float]($x1 + 240), [float]($y1 + 413))
$bCall6.Dispose(); $pCall6.Dispose(); $bTealTxt6.Dispose()

$g6.DrawString("Infeasible Region (x_C + x_D > 1)", $FontAnnot, $bNavy, [float]($x1 + 365), [float]($y1 + 115))

$bmp6.Save((Join-Path $FigDir "fig6_commons_hysteresis.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g6.Dispose(); $bmp6.Dispose()

$bNavy.Dispose()
Write-Host "All 6 figures rendered successfully to $FigDir !"

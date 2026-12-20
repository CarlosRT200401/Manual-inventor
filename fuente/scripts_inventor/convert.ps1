param([string]$Root = "C:\Users\CarlosRT\Documents\Github\ML y DL\Manual_Inventor")
Add-Type -AssemblyName System.Drawing
$src = Join-Path $Root "img"; $dst = Join-Path $Root "manual\img"
New-Item -ItemType Directory -Force $dst | Out-Null
$codec = [System.Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | Where-Object { $_.MimeType -eq 'image/jpeg' }
$ep = New-Object System.Drawing.Imaging.EncoderParameters 1
$ep.Param[0] = New-Object System.Drawing.Imaging.EncoderParameter ([System.Drawing.Imaging.Encoder]::Quality), 78L
Get-ChildItem $src -Filter *.png | ForEach-Object {
    $im = [System.Drawing.Image]::FromFile($_.FullName)
    $w = [Math]::Min(1440, $im.Width); $h = [int]($im.Height * $w / $im.Width)
    $bm = New-Object System.Drawing.Bitmap $w, $h
    $g = [System.Drawing.Graphics]::FromImage($bm); $g.InterpolationMode = 'HighQualityBicubic'
    $g.DrawImage($im, 0, 0, $w, $h); $g.Dispose()
    $bm.Save((Join-Path $dst ($_.BaseName + ".jpg")), $codec, $ep); $bm.Dispose(); $im.Dispose()
}
# hoja de contactos
$list = $args
if ($list.Count -gt 0) {
    $cols = 5; $tw = 384; $th = 206; $rows = [Math]::Ceiling($list.Count / $cols)
    $sheet = New-Object System.Drawing.Bitmap ($cols * $tw), ($rows * ($th + 16))
    $g = [System.Drawing.Graphics]::FromImage($sheet); $g.Clear([System.Drawing.Color]::White)
    $f = New-Object System.Drawing.Font "Arial", 9
    for ($i = 0; $i -lt $list.Count; $i++) {
        $p = Join-Path $src ($list[$i] + ".png"); if (-not (Test-Path $p)) { continue }
        $im = [System.Drawing.Image]::FromFile($p)
        $x = ($i % $cols) * $tw; $y = [Math]::Floor($i / $cols) * ($th + 16)
        $g.DrawImage($im, $x, $y + 14, $tw - 4, $th - 4); $g.DrawString($list[$i], $f, [System.Drawing.Brushes]::Black, $x, $y)
        $im.Dispose()
    }
    $sheet.Save((Join-Path $Root "tools\contactos.png")); $g.Dispose()
}
(Get-ChildItem $dst | Measure-Object Length -Sum).Sum / 1MB

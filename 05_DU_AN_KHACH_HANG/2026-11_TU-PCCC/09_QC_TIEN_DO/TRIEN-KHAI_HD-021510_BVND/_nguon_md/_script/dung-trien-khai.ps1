# Dựng .docx + .pdf cho bộ triển khai đơn hàng 021510 từ .md nguồn bằng script chung 09_CONG_CU\dung-docx-iso.ps1.
# TRƯỚC KHI CHẠY: giữ khóa ở 00_DIEU_PHOI_CHUNG\KHOA-OFFICE.md (HT-017).
# Dùng: powershell -File dung-trien-khai.ps1 [-Loc 'HD021510_PCCC-F14*']
# Tên file: HD021510_<mã biểu>_<tên>_v1.0.md ; mã in trên khung là <mã biểu> (riêng file 00 là HD021510-00).
param([string]$Loc = 'HD021510_*')
$ErrorActionPreference = 'Continue'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$src = Split-Path -Parent $here
$out = Split-Path -Parent $src
$goc = (Resolve-Path (Join-Path $out '..\..\..\..')).Path
$tool = Join-Path $goc '09_CONG_CU\dung-docx-iso.ps1'
$log = Join-Path $here 'dung-trien-khai.log'
"== $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') bat dau, loc $Loc" | Out-File -LiteralPath $log -Encoding utf8 -Append
foreach ($f in (Get-ChildItem -LiteralPath $src -Filter "$Loc.md" | Sort-Object Name)) {
  $p = $f.BaseName -split '_'
  $ma = if ($p[1] -match '^\d\d$') { 'HD021510-' + $p[1] } else { $p[1] }
  $pb = if ($f.BaseName -match '_v(\d+\.\d+)$') { $matches[1] } else { '1.0' }
  $docx = Join-Path $out ($f.BaseName + '.docx')
  $r = & powershell -NoProfile -ExecutionPolicy Bypass -File $tool -Md $f.FullName -Out $docx -Ma $ma -PhienBan $pb -MaNgay ' ' -Loai TaiLieu 2>&1 | Out-String
  $dong = "$(Get-Date -Format 'HH:mm:ss') $($f.BaseName): " + (($r -split "`r?`n" | Where-Object { $_ -match 'TRANG|TIEN-TRINH-SOT|rror|Exception|throw|At ' }) -join ' | ')
  $dong | Out-File -LiteralPath $log -Encoding utf8 -Append
  $dong
}
"== $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') xong" | Out-File -LiteralPath $log -Encoding utf8 -Append

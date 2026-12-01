# Do trang cuoi cua tung file .docx: so trang, noi dung trang cuoi cao bao nhieu pt va chiem bao nhieu % phan than trang.
# Dung de bat loi "PDF thua trang gan trang": trang cuoi chi co vai dong hoac chi con bang ky.
# TRUOC KHI CHAY: giu khoa o 00_DIEU_PHOI_CHUNG\KHOA-OFFICE.md (HT-017). Chi mo doc, khong luu.
# Dung: powershell -File kiem-trang-cuoi.ps1 -ThuMuc <thu muc co .docx> [-Nguong 35]
#   In moi file: TRANG | cao trang cuoi (pt) | % kin | canh bao THUA-TRANG khi so trang >= 2 va % kin < Nguong.
param([Parameter(Mandatory)][string[]]$ThuMuc, [int]$Nguong = 35)
$ErrorActionPreference = 'Stop'
function Tha($o) { if ($null -ne $o) { try { [void][Runtime.InteropServices.Marshal]::FinalReleaseComObject($o) } catch { } } }
$w = New-Object -ComObject Word.Application
$w.Visible = $false; $w.DisplayAlerts = 0
try {
  foreach ($tm in $ThuMuc) {
    foreach ($f in (Get-ChildItem -LiteralPath $tm -Filter *.docx | Sort-Object Name)) {
      $doc = $w.Documents.Open($f.FullName, $false, $true)
      try {
        $doc.Repaginate()
        $trang = $doc.ComputeStatistics(2)
        $ps = $doc.PageSetup; $cao = [double]$ps.PageHeight; $tren = [double]$ps.TopMargin; $duoi = [double]$ps.BottomMargin; Tha $ps
        # doan cuoi co chu (bo cac doan trong o cuoi)
        $pars = $doc.Paragraphs; $k = $pars.Count; $y = 0.0; $tr = 0
        while ($k -ge 1) {
          $p = $pars.Item($k); $r = $p.Range
          if ($r.Text.Trim([char]13, [char]7, ' ') -ne '') {
            $e = $doc.Range($r.End - 1, $r.End - 1)
            $y = [double]$e.Information(6); $tr = [int]$e.Information(3)
            # cong them chieu cao mot dong
            $pf = $r.ParagraphFormat; $fs = $r.Font; $y += [double]$fs.Size * 1.3; Tha $fs; Tha $pf; Tha $e; Tha $r; Tha $p; break
          }
          Tha $r; Tha $p; $k--
        }
        Tha $pars
        $than = $cao - $tren - $duoi; $h = [Math]::Max(0, $y - $tren); $pt = [Math]::Round(100 * $h / $than)
        $cb = if ($trang -ge 2 -and $tr -eq $trang -and $pt -lt $Nguong) { 'THUA-TRANG' } elseif ($tr -lt $trang) { 'TRANG-TRANG-CUOI' } else { '' }
        '{0} | {1} trang | trang cuoi {2:0} pt | {3}% | {4}' -f $f.BaseName, $trang, $h, $pt, $cb
      } finally { $doc.Close([ref]0); Tha $doc }
    }
  }
} finally {
  try { $nt = $w.NormalTemplate; $nt.Saved = $true; Tha $nt } catch { }
  $w.Quit([ref]0); Tha $w; [GC]::Collect(); [GC]::WaitForPendingFinalizers()
}

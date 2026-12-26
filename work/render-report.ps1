$lines = Get-Content outputs/EXPERIMENT_REPORT.md
$body = [System.Collections.Generic.List[string]]::new()
$inCode = $false
$inTable = $false
$paragraph = [System.Collections.Generic.List[string]]::new()
function Flush-Paragraph { if ($paragraph.Count -gt 0) { $txt = [System.Net.WebUtility]::HtmlEncode(($paragraph -join ' ')); $body.Add("<p>$txt</p>"); $paragraph.Clear() } }
foreach ($line in $lines) {
  if ($line.Trim() -eq '```text' -or $line.Trim() -eq '```') {
    Flush-Paragraph
    if ($inTable) { $body.Add('</tbody></table>'); $inTable=$false }
    if ($inCode) { $body.Add('</pre>'); $inCode=$false } else { $body.Add('<pre class="chart">'); $inCode=$true }
    continue
  }
  if ($inCode) { $body.Add([System.Net.WebUtility]::HtmlEncode($line)); continue }
  if ($line -match '^\|') {
    Flush-Paragraph
    $cells = @($line.Trim('|').Split('|') | ForEach-Object { $_.Trim() })
    if ($cells -match '^:?-+:?$') { continue }
    if (-not $inTable) { $body.Add('<table><thead><tr>'); foreach($c in $cells){$body.Add('<th>'+[System.Net.WebUtility]::HtmlEncode($c)+'</th>')}; $body.Add('</tr></thead><tbody>'); $inTable=$true }
    else { $body.Add('<tr>'); foreach($c in $cells){$body.Add('<td>'+[System.Net.WebUtility]::HtmlEncode($c)+'</td>')}; $body.Add('</tr>') }
    continue
  }
  if ($inTable) { $body.Add('</tbody></table>'); $inTable=$false }
  if ($line -match '^#{1,3} ') { Flush-Paragraph; $level = ($line -split ' ')[0].Length; $title = [System.Net.WebUtility]::HtmlEncode($line.Substring($level+1)); if($level -eq 1){$body.Add("<h1>$title</h1>")} elseif($level -eq 2){$body.Add("<h2>$title</h2>")} else {$body.Add("<h3>$title</h3>")}; continue }
  if ($line -match '^- ') { Flush-Paragraph; $body.Add('<p class="bullet">&#8226; '+[System.Net.WebUtility]::HtmlEncode($line.Substring(2))+'</p>'); continue }
  if ([string]::IsNullOrWhiteSpace($line)) { Flush-Paragraph; continue }
  $paragraph.Add($line.Trim())
}
Flush-Paragraph
if ($inTable) {$body.Add('</tbody></table>')}
$html = @"
<!doctype html><html><head><meta charset="utf-8"><title>Comparative Experiment Report</title><style>@page{size:letter;margin:0.78in}body{font-family:Georgia,'Times New Roman',serif;color:#263244;font-size:10.5pt;line-height:1.45}h1{font-size:24pt;color:#20304a;margin:0 0 12pt;border-bottom:2px solid #d7e0ed;padding-bottom:8pt}h2{font-size:16pt;color:#20304a;margin:20pt 0 7pt}h3{font-size:12pt;color:#3e5b7a;margin:14pt 0 5pt}p{margin:0 0 8pt;text-align:justify}.bullet{margin-left:14pt}table{border-collapse:collapse;width:100%;margin:10pt 0 14pt;font-size:9pt;break-inside:avoid}th{background:#20304a;color:white;text-align:left;padding:7px;border:1px solid #d3dbe6}td{padding:6px;border:1px solid #d3dbe6;vertical-align:top}tbody tr:nth-child(even){background:#f3f6fa}pre.chart{font-family:Consolas,monospace;background:#f2f5f9;border-left:3px solid #526f94;padding:12pt;color:#20304a;font-size:10pt;break-inside:avoid}footer{position:fixed;bottom:-.45in;left:0;right:0;text-align:right;color:#718096;font-size:8pt}</style></head><body>$($body -join "`n")<footer>AI-Assisted Development Experiment</footer></body></html>
"@
Set-Content -Encoding utf8 outputs/report_print.html $html

$zipPath = 'C:/Users/kanda/AI-Codebase-Assistant/backend/tests/test_upload.zip'
if (-not (Test-Path $zipPath)) {
  [System.IO.Compression.ZipFile]::CreateFromDirectory('C:/Users/kanda/AI-Codebase-Assistant/backend/tests', $zipPath) | Out-Null
}
$bytes = [System.IO.File]::ReadAllBytes($zipPath)
$form = [System.Net.Http.MultipartFormDataContent]::new()
$content = [System.Net.Http.ByteArrayContent]::new($bytes)
$content.Headers.ContentType = [System.Net.Http.Headers.MediaTypeHeaderValue]::new('application/zip')
$form.Add($content, 'file', 'demo.zip')
$client = [System.Net.Http.HttpClient]::new()
$response = $client.PostAsync('http://127.0.0.1:8011/upload', $form).GetAwaiter().GetResult()
Write-Output $response.StatusCode
Write-Output $response.Content.ReadAsStringAsync().GetAwaiter().GetResult()

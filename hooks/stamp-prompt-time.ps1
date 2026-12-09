# Emit the Codex hook response for screenshot-related prompts.
$submittedAt = [DateTimeOffset]::UtcNow.ToUnixTimeSeconds()
try {
    [Console]::InputEncoding = [Text.Encoding]::UTF8
    $payload = [Console]::In.ReadToEnd() | ConvertFrom-Json -ErrorAction Stop
} catch {
    exit 0
}

if ($payload.prompt -is [string] -and $payload.prompt -match 'screenshot|look at (this|the|that|my)') {
    @{
        hookSpecificOutput = @{
            hookEventName = 'UserPromptSubmit'
            additionalContext = "[message-submitted-at-epoch: $submittedAt]"
        }
    } | ConvertTo-Json -Compress
}

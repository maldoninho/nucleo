# BACKUP AND SECURITY

## Backup

### Create backup

```bash
biblioteca backup
```

Backup file saved to `storage/backups/biblioteca_backup_YYYYMMDD_HHMMSS.db`

### Restore

Manually copy backup file to `storage/sqlite/biblioteca.db`.

## Security

### Secret Detection

BIBLIOTECA scans all memory content for:

- API keys and tokens (apikey, secret, token patterns)
- OpenAI-style keys (sk-..., pk-...)
- GitHub tokens (ghp_, gho_, ghu_, ghs_, ghr_)
- AWS access keys (AKIA...)
- JWT tokens
- SSH private keys
- Generic password patterns

If a secret is detected, the memory is rejected with an error.

### Access Logging

All write operations are logged to `access_logs` and `writeback_logs` tables.

### Isolation

- Memories are scoped by `project_id`
- Search can filter by project to prevent cross-project leakage

## Configuration

See `.env.example` and `biblioteca.yaml` for configuration options.

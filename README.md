# GitHub Activity Generator

Generate dated git commits over a selected period and optionally push them to
an empty GitHub repository.

## Requirements

- Python 3
- Git
- An empty remote repository if you want the script to push the generated
  commits

Check your local Git identity:

```powershell
git config --global user.name
git config --global user.email
```

Set it if needed:

```powershell
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
```

## Basic Usage

```powershell
python contribute.py --start_date=2025-01-01 --period=30 --max_commits=12 --frequency=60 --repository=git@github.com:YOUR_USERNAME/YOUR_REPO.git
```

This considers the dates from `2025-01-01` through `2025-01-30`.

For each day in that period:

- `--frequency=60` gives the day about a 60% chance of receiving commits.
- If the day is selected, `--max_commits=12` creates a random number of commits
  from 1 to 12.
- Commit times start at `20:00`, then `20:01`, `20:02`, and so on.

## Weekdays Only

Use any of these equivalent flags to skip Saturdays and Sundays:

```powershell
python contribute.py --start_date=2025-01-01 --period=30 --max_commits=12 --frequency=60 --no_weekend --repository=git@github.com:YOUR_USERNAME/YOUR_REPO.git
```

Accepted weekend flags:

- `-nw`
- `--no_weekends`
- `--no_weekend`
- `--no-weekends`
- `--no-weekend`

## SSH Setup For GitHub

If pushing with an SSH URL fails with `Permission denied (publickey)`, check
your GitHub SSH authentication:

```powershell
ssh -T git@github.com
```

If you do not have a key yet:

```powershell
ssh-keygen -t ed25519 -C "your-github-email@example.com"
Get-Content ~/.ssh/id_ed25519.pub
```

Add the printed public key to GitHub:

```text
GitHub -> Settings -> SSH and GPG keys -> New SSH key
```

Then test again:

```powershell
ssh -T git@github.com
```

## Options

| Option | Description |
| --- | --- |
| `-sd`, `--start_date`, `--start-date` | First date to consider, in `YYYY-MM-DD` format. |
| `-p`, `--period` | Number of calendar days to consider, including the start date. Requires `--start_date`. |
| `-mc`, `--max_commits` | Maximum commits per active day. The script randomly chooses from 1 to this value. Values are clamped to 1 through 20. Default: `10`. |
| `-fr`, `--frequency` | Percentage chance that each day receives commits. Must be 0 through 100. Default: `80`. |
| `-nw`, `--no_weekends`, `--no_weekend`, `--no-weekends`, `--no-weekend` | Skip commits on Saturdays and Sundays. |
| `-r`, `--repository` | Empty remote repository URL. SSH and HTTPS URLs are accepted. |
| `-un`, `--user_name` | Override `user.name` for the generated repository. |
| `-ue`, `--user_email` | Override `user.email` for the generated repository. |
| `-db`, `--days_before` | Legacy mode: start this many days before the current date. Default: `365`. |
| `-da`, `--days_after` | Legacy mode: include this many days after the current date. Default: `0`. |

## Examples

Generate commits for 30 days:

```powershell
python contribute.py --start_date=2025-01-01 --period=30 --max_commits=12 --frequency=60 --repository=git@github.com:YOUR_USERNAME/YOUR_REPO.git
```

Generate commits for a full year:

```powershell
python contribute.py --start_date=2025-01-01 --period=365 --max_commits=12 --frequency=60 --repository=git@github.com:YOUR_USERNAME/YOUR_REPO.git
```

Generate commits for every day in the period:

```powershell
python contribute.py --start_date=2025-01-01 --period=30 --max_commits=12 --frequency=100 --repository=git@github.com:YOUR_USERNAME/YOUR_REPO.git
```

Generate weekdays only:

```powershell
python contribute.py --start_date=2025-01-01 --period=30 --max_commits=12 --frequency=60 --no-weekend --repository=git@github.com:YOUR_USERNAME/YOUR_REPO.git
```

Use a specific commit author for the generated repository:

```powershell
python contribute.py --start_date=2025-01-01 --period=30 --max_commits=12 --frequency=60 --user_name="Your Name" --user_email="your-email@example.com" --repository=git@github.com:YOUR_USERNAME/YOUR_REPO.git
```

## Notes

- The remote repository should be empty and not initialized with a README,
  license, or `.gitignore`.
- The script creates a local folder named after the repository.
- `--repository` controls where the commits are pushed; it does not affect the
  generated date range.

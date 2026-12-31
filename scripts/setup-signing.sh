#!/usr/bin/env bash
# One-time per clone: sign every commit with your SSH key.
# The same public key must be added on GitHub as a *Signing* key
# (Settings -> SSH and GPG keys -> New SSH key -> Key type: Signing Key),
# otherwise GitHub shows commits as Unverified.
set -euo pipefail
key="${1:-$HOME/.ssh/id_ed25519.pub}"
email="$(git config user.email)"
git config gpg.format ssh
git config user.signingkey "$key"
git config commit.gpgsign true
git config tag.gpgsign true
mkdir -p "$HOME/.ssh"
touch "$HOME/.ssh/allowed_signers"
grep -qF "$(cut -d' ' -f2 "$key")" "$HOME/.ssh/allowed_signers" || \
  echo "$email $(cat "$key")" >> "$HOME/.ssh/allowed_signers"
git config gpg.ssh.allowedSignersFile "$HOME/.ssh/allowed_signers"
echo "signing configured with $key for $email"
echo "verify locally: git log --format='%h %G? %GS %s'  (G = good signature)"

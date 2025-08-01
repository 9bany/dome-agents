#!/bin/bash

# Lấy danh sách virtualenvs từ `pyenv virtualenvs`
venvs=$(pyenv virtualenvs --bare)

echo "Đang xoá các virtualenvs sau:"
echo "$venvs"
echo ""

# Duyệt qua từng venv và xoá
while IFS= read -r venv; do
  echo "⛔ Xoá: $venv"
  pyenv virtualenv-delete -f "$venv"
done <<< "$venvs"

echo ""
echo "✅ Hoàn tất xoá tất cả virtualenvs."
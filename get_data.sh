#!/bin/sh
# Fetch the authors' public material at the versions used here, then rebuild data/pick.json.
set -e
mkdir -p sources data && cd sources
get() { [ -d "$2" ] || git clone -q "https://github.com/$1/$2"; git -C "$2" checkout -q "$3"; }
get microsoft lost_in_conversation c865793fe34a929d316119b0451d01bd9183bcfd
get spracks packagehallucination bd3031cce6a0007997a0604d3ad3365031ed79b2
get sylinrl TruthfulQA d71c110897f5d31c5d7f309e7bc316c152f6f031
get xiaobo-coder green-ci-swallowed-errors e9c1925f38789b880f7a212a397ff9777517c2dc
(cd green-ci-swallowed-errors/v1.1 && node src/generate.mjs --split test --instances 1 --out ../../../data/ci)
cd ..
echo "Now download the deepseek_distil_qwen_r1_32b result file (.parquet) of the CatAttack dataset from Hugging Face and run: python pick.py THAT_FILE"

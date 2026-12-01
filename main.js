// Fluffy High-Protein Donuts — make.fun "Donut Duel" entry (program/v1).
//
// Writes the complete 1 kg high-protein donut recipe to /output/entry.txt,
// exactly as the sealed scorer expects: one UTF-8 text of 1–1000 characters.
// The recipe itself lives in recipe.txt beside this file so the text the
// program emits is a single, reviewable source of truth.
'use strict';

const fs = require('node:fs');
const path = require('node:path');

const RECIPE_FILE = path.join(__dirname, 'recipe.txt');
const OUTPUT_FILE = '/output/entry.txt';

function main() {
  const recipe = fs.readFileSync(RECIPE_FILE, 'utf8');

  if (recipe.length < 1 || recipe.length > 1000) {
    throw new Error(
      `Recipe must be 1–1000 characters, got ${recipe.length}.`,
    );
  }

  fs.mkdirSync(path.dirname(OUTPUT_FILE), { recursive: true });
  fs.writeFileSync(OUTPUT_FILE, recipe, 'utf8');
  console.log(`Wrote ${recipe.length} characters to ${OUTPUT_FILE}`);
}

main();

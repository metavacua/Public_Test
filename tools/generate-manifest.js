const fs = require('fs');
const path = require('path');

const SRC_DIR = 'src';
const MANIFEST_PATH = 'manifest.json';

function generateManifest() {
  // Check if src directory exists, if not, create it
  if (!fs.existsSync(SRC_DIR)) {
    fs.mkdirSync(SRC_DIR);
  }

  const srcFiles = fs.readdirSync(SRC_DIR);

  const components = srcFiles.filter(file => file.endsWith('.jsx') && !file.endsWith('.test.jsx'));
  const tests = srcFiles.filter(file => file.endsWith('.test.jsx'));

  const manifest = {
    components,
    tests,
  };

  fs.writeFileSync(MANIFEST_PATH, JSON.stringify(manifest, null, 2));
  console.log(`Manifest created at ${MANIFEST_PATH}`);
}

generateManifest();
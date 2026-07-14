#!/usr/bin/env node
const fs = require('fs');
const path = require('path');
const os = require('os');

function copyRecursiveSync(src, dest) {
  const exists = fs.existsSync(src);
  const stats = exists && fs.statSync(src);
  const isDirectory = exists && stats.isDirectory();
  if (isDirectory) {
    if (!fs.existsSync(dest)) {
      fs.mkdirSync(dest, { recursive: true });
    }
    fs.readdirSync(src).forEach((childItemName) => {
      copyRecursiveSync(path.join(src, childItemName), path.join(dest, childItemName));
    });
  } else {
    fs.copyFileSync(src, dest);
  }
}

function printUsage() {
  console.log(`
Usage:
  npx zlambov-antigravity-skills --global        Installs global skills to ~/.gemini/config/skills/
  npx zlambov-antigravity-skills --local <path>  Installs project-specific templates to <path>/.agents/skills/
  npx zlambov-antigravity-skills --help          Displays this help message
  `);
}

function main() {
  const args = process.argv.slice(2);
  
  if (args.length === 0 || args.includes('--help') || args.includes('-h')) {
    printUsage();
    process.exit(0);
  }
  
  const packageRootDir = path.join(__dirname, '..');
  
  if (args.includes('--global') || args.includes('-g')) {
    const globalDest = path.join(os.homedir(), '.gemini', 'config', 'skills');
    const globalSrc = path.join(packageRootDir, 'global_skills');
    
    if (!fs.existsSync(globalSrc)) {
      console.error(`Error: Source directory ${globalSrc} does not exist inside the package.`);
      process.exit(1);
    }
    
    console.log(`Installing global skills to: ${globalDest}...`);
    try {
      copyRecursiveSync(globalSrc, globalDest);
      console.log('✅ Global skills installed successfully!');
    } catch (err) {
      console.error('❌ Failed to install global skills:', err.message);
      process.exit(1);
    }
  } else if (args.includes('--local') || args.includes('-l')) {
    const localIdx = args.findIndex(arg => arg === '--local' || arg === '-l');
    const targetPath = args[localIdx + 1];
    
    if (!targetPath) {
      console.error('Error: Please specify the project directory path after --local / -l.');
      printUsage();
      process.exit(1);
    }
    
    const absoluteTargetDir = path.resolve(targetPath);
    if (!fs.existsSync(absoluteTargetDir)) {
      console.error(`Error: The specified target directory does not exist: ${absoluteTargetDir}`);
      process.exit(1);
    }
    
    const localDest = path.join(absoluteTargetDir, '.agents', 'skills');
    const localSrc = path.join(packageRootDir, 'project_templates');
    
    if (!fs.existsSync(localSrc)) {
      console.error(`Error: Source directory ${localSrc} does not exist inside the package.`);
      process.exit(1);
    }
    
    console.log(`Installing local skill templates to: ${localDest}...`);
    try {
      copyRecursiveSync(localSrc, localDest);
      console.log('✅ Local project skill templates installed successfully!');
    } catch (err) {
      console.error('❌ Failed to install local skills:', err.message);
      process.exit(1);
    }
  } else {
    console.error(`Unknown argument(s): ${args.join(' ')}`);
    printUsage();
    process.exit(1);
  }
}

main();

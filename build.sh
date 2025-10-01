#!/bin/bash

# Build script for the site

echo "Building the site..."

# Create build directory
BUILD_DIR="dist"
rm -rf $BUILD_DIR
mkdir -p $BUILD_DIR

# Copy files to build directory
echo "Copying files to $BUILD_DIR..."
cp index.html $BUILD_DIR/
cp styles.css $BUILD_DIR/
cp script.js $BUILD_DIR/

echo "Build completed successfully!"
echo "Site files are in the $BUILD_DIR directory"
echo ""
echo "To view the site, open $BUILD_DIR/index.html in a browser"
echo "Or run: python3 -m http.server 8000 --directory $BUILD_DIR"

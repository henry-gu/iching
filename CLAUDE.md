# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is an I Ching (易经) divination web application that provides users with interpretations of the 64 hexagrams from the ancient Chinese Book of Changes. The application features rich interpretations for each hexagram including fortune, wealth, household, and health aspects.

## Architecture & Structure

- **iching.html**: Main web application with complete frontend implementation including CSS styling, JavaScript logic, and embedded hexagram data
- **iching_data.json**: Contains hexagram data in JSON format (backup/export of data)
- **find_short_entries.py**: Python script to identify short interpretation texts (less than 30 characters) in the HTML file for expansion
- **extend_entries.py**: Python script to expand short interpretation texts using predefined mappings and general extensions
- **iching-v1.html, iching-v2.html, iching-backup.html**: Versioned copies of the application

## Key Features

- Interactive I Ching divination with randomized hexagram generation
- Detailed interpretations for each of the 64 hexagrams
- Fortune, wealth, household, and health readings for each hexagram
- Line-by-line interpretations for changing lines
- Responsive design with traditional Chinese aesthetic
- Trigram composition visualization

## Development Workflow

### Working with Interpretations

- Hexagram interpretations are embedded directly in the HTML file in the `hexagramData` JavaScript object
- Short interpretation texts (<30 characters) can be identified using `find_short_entries.py`
- Short texts can be expanded using `extend_entries.py` with predefined mappings
- When adding or modifying interpretations, ensure they're sufficiently detailed (at least 30+ characters)

### Building and Running

- The application is a single-page HTML application with no build step required
- Simply open `iching.html` in a web browser to run the application
- All assets (CSS, JavaScript, fonts) are either embedded or loaded from CDNs

### Modifying Hexagram Data

- Edit the `hexagramData` JavaScript object in `iching.html` to modify interpretations
- Each hexagram has the following structure:
  ```javascript
  '䷀': {
    name: '乾',           // Chinese name
    lines: [1, 1, 1, 1, 1, 1],  // Line configuration (1=Yang, 0=Yin from bottom to top)
    pinyin: 'qián',       // Pinyin pronunciation
    number: 1,            // Hexagram number (1-64)
    "fortune": "...",     // Fortune interpretation
    "wealth": "...",      // Wealth interpretation
    "household": "...",   // Household/family interpretation
    "health": "..."       // Health interpretation
  }
  ```

### Scripts for Data Management

- `find_short_entries.py`: Identifies interpretation texts shorter than 30 characters
- `extend_entries.py`: Expands short interpretation texts using mappings in the script
- Run scripts using: `python find_short_entries.py` or `python extend_entries.py`

## Code Style

- Maintain traditional Chinese aesthetic in UI and terminology
- Preserve existing JavaScript structure and naming conventions
- Follow existing CSS styling patterns for consistency
- Keep interpretation texts informative and at least 30+ characters for meaningful content
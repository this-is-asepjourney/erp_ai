/**
 * Node-RED Settings
 * Configuration untuk Node-RED flows
 */

module.exports = {
    // Flow file name
    flowFile: 'flows.json',
    
    // User directory
    userDir: '/data',
    
    // Node-RED UI
    uiPort: process.env.PORT || 1880,
    
    // Logging
    logging: {
        console: {
            level: "info",
            metrics: false,
            audit: false
        }
    },
    
    // Editor theme
    editorTheme: {
        projects: {
            enabled: false
        }
    },
    
    // Function node settings
    functionGlobalContext: {
        // Global variables accessible in function nodes
    }
};

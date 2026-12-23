const { getDefaultConfig } = require('expo/metro-config');
const path = require('node:path');
const config = getDefaultConfig(__dirname);
// The web and native profile screens share their API contract and pure helpers.
config.watchFolders = [path.resolve(__dirname, '../shared')];

const originalResolveRequest = config.resolver.resolveRequest;
config.resolver.resolveRequest = (context, moduleName, platform) => {
  try {
    return (originalResolveRequest || context.resolveRequest)(context, moduleName, platform);
  } catch (err) {
    if (moduleName.endsWith('.js') && (moduleName.startsWith('./') || moduleName.startsWith('../'))) {
      try {
        const stripped = moduleName.replace(/\.js$/, '');
        return (originalResolveRequest || context.resolveRequest)(context, stripped, platform);
      } catch (_) {
        // rethrow original
      }
    }
    throw err;
  }
};

module.exports = config;

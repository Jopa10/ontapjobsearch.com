// Node's test runner does not bundle CSS modules. Preserve class names for
// markup assertions without executing styles or changing the application.
require.extensions[".css"] = function (module, filename) {
  if (!filename.endsWith(".module.css")) throw new Error("Unexpected global CSS import in unit test: " + filename);
  module.exports = new Proxy({}, {
    get(_target, key) {
      if (key === "__esModule") return false;
      return typeof key === "string" ? key : undefined;
    },
  });
};

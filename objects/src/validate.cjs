/* Validate the real, external resources using the Khronos validator on disk. */
const fs = require("node:fs")
const path = require("node:path")
const roots = [__dirname, path.resolve(__dirname, "../../../tools")]
const validator = require(require.resolve("gltf-validator", { paths: roots }))

async function validate(file) {
  const data = new Uint8Array(fs.readFileSync(file))
  const report = await validator.validateBytes(data, {
    uri: path.basename(file),
    maxIssues: 0,
    externalResourceFunction: async (uri) => {
      if (!/^\.\.\/textures\/[a-z0-9_-]+\.png$/.test(uri)) throw new Error("Unexpected URI")
      return new Uint8Array(fs.readFileSync(path.resolve(path.dirname(file), uri)))
    }
  })
  const result = report.issues
  const counts = {}
  for (const {code} of result.messages) counts[code] = (counts[code] || 0) + 1
  console.log(JSON.stringify({file: path.basename(file), version: report.validatorVersion,
    errors: result.numErrors, warnings: result.numWarnings, counts,
    problems: result.messages.filter(m => m.severity < 2).slice(0, 5)}))
  if (result.numErrors || result.numWarnings) process.exitCode = 1
}

async function main() {
  for (const f of process.argv.slice(2)) await validate(f)
}
main().catch(e => {
  console.error(e.message)
  process.exitCode = 1
})

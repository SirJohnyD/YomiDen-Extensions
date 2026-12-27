# Patched plugins whose upstream changed

Our patch is still served. Diff `plugins/vendor/lnreader/<id>.js` against the patch, port what is needed, bump `// ydn-patch: N`, then run `python3 tools/aggregate.py --ack-patch <id>`.

## NovelDex (`noveldex`)

- upstream version: 1.1.0
- patch based on sha256: `2e03b536b00f2b5050910cc2cac41daa226a167a604ac024319eacdc563adc66`
- upstream now: `8ee4ab97a4cd66dc6443fa0dad8d331d3798649bae98131b5df78de0091137b1`
- upstream file: https://raw.githubusercontent.com/LNReader/lnreader-plugins/fc1190c49c6420e734e5101d02462dfe6d464278/.js/src/plugins/english/noveldex.js
- compare: `plugins/vendor/lnreader/noveldex.js` vs `plugins/patches/noveldex.js`


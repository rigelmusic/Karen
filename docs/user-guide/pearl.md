# Pearl CLI Integration

Karen includes a thin `karen pearl` wrapper for Pearl's native command
line tools. It does not replace Pearl's node or wallet; it makes the common
commands discoverable from the same CLI users use for mining.

## Binary Discovery

`karen pearl` looks for `pearld`, `oyster`, and `prlctl` on `PATH`, then under
`$PEARL_HOME/bin`.

```bash
export PEARL_HOME=/path/to/pearl
karen pearl doctor
```

## Native Pass-Through

Use pass-through commands when you need the full Pearl surface:

```bash
karen pearl node -- --help
karen pearl wallet -- --help
karen pearl ctl -- --help
```

These map directly to:

| Karen command | Pearl binary |
|---|---|
| `karen pearl node` | `pearld` |
| `karen pearl wallet` | `oyster` |
| `karen pearl ctl` | `prlctl` |

The command format is always `karen pearl <command>`. Pearl-native arguments
go after that command. Use `--` before Pearl arguments when the arguments begin
with dashes and you want to make the pass-through boundary explicit.

## Wallet Address Helper

If Oyster is already running, generate a mining address through wallet RPC:

```bash
karen pearl address \
  -u rpcuser \
  -P rpcpass \
  -s localhost:44207
```

The helper uses `prlctl --wallet` and defaults to `--notls`, which matches the
local validation flow. Use `--tls --skipverify` if your Oyster RPC endpoint is
serving TLS with a local certificate.

## Boundary

`karen mine` is the Karen mining lifecycle. `karen pearl` is an escape
hatch to Pearl's native node, wallet, and RPC tools. For advanced node or
wallet administration, Pearl's own help output is the source of truth.

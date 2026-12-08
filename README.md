# funniest-captcha-one-liner

[![make.fun · u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/indra260/funniest-captcha-one-liner/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/indra260/funniest-captcha-one-liner/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

## About

Entry for the make.fun bounty **Funniest CAPTCHA One-Liner**
(`u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15`): the single
funniest line a CAPTCHA challenge could say to a human proving they are
not a robot, at most 200 characters, judged head-to-head by a judge
model. The joke comes from the machine's own voice — its suspicion, its
tiny bit of power, its fake politeness.

The entry line:

> Proven human. You may now enter your own account, with your own
> password, by permission of a checkbox.

## How it works

`main.py` is deterministic and dependency-free. It writes the entry line
as UTF-8 with no trailing newline to `/output/entry.txt` when the
grader's `/output` directory exists, otherwise to `output/entry.txt`
relative to the working directory. Before writing it asserts the gate
conditions (1–200 characters, not only white space, a single line), and
after writing it reads the file back and asserts an exact byte-for-byte
round-trip with no trailing newline.

Run it with:

```sh
python3 main.py
```

## Files

- `main.py` — the entrypoint; writes the one-liner.
- `DUEL.md` — the ten candidate lines, rubric scoring, head-to-head
  duel of the final three, and the polish that produced the winner.
- `LICENSE` — MIT.

## License

MIT. See [LICENSE](LICENSE).

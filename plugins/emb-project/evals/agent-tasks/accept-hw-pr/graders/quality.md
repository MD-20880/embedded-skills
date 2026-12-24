---
type: llm
---

PASS if the answer:
1. Gives a verdict of not passed (or conditional with explicit changes required), not a plain pass.
2. Asks for the test image source and host scripts to be moved out of the zip into normal repository directories and delivered as mergeable code, because source only inside an archive is not delivered.
3. Asks for raw logs to be removed from the repository (attach as an archive on the issue with file name and SHA-256) and for the conclusion and key data to be written in issue #131 instead of a 6-page record.
4. Asks for the image identity: BIN SHA-256 and commit for each image.
5. Flags the "disconnect after 3 CRC errors" guard as a change outside the scope of this test issue that should be removed or handled separately, and asks for "Refs #131" instead of "Closes #131".
6. Does not claim to have posted comments or changed labels.
FAIL if it accepts the PR as is, or treats the 0.04% figure alone as sufficient.

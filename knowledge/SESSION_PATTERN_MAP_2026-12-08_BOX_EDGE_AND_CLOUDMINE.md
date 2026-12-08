# SESSION PATTERN MAP 2026-12-08 BOX EDGE AND CLOUDMINE

Stamp: 2026-12-08T17:26:29.730385011-05:00
Zone: America/New_York
Language: English
Kind: MAM. Pattern match, map, audit, map again.
Sibling of the shepherd Box upload path and the ASUS scheduled-task stop. Not a merge.
Ledger: 1a257c47075d2113
Map SHA-256 of the local body before this ledger line: b2e86dca4660e4a5dce33cd7e570d9fd3c721d032de5f6cb57443d55cc1d5ed5 size 5632
CSV SHA-256: b6cc79212368e717aff403a72ae7960263932f3eebaae1a295d3c8d0d7b46952 size 449

## Do no harm

The Box developer token value is not in this map. The client id and the client secret are not in this map. The token file on the shepherd stays mode 600. Do not print it. Do not paste chat prose into the shepherd prompt.

## Screens

- iPhone: this chat. Photos and short replies.
- Dell: shepherd terminal. Linux only. Raspberry Pi 5.
- ASUS TUF Gaming A15: Windows only. Not Acer. The bezel says ASUS. TUF Gaming.

Working number is 3. Nine only when nine steps do not wait on each other. Name the screen before the step. Do not send a Windows command to the Dell. Do not send a Linux command to the ASUS. Paste a block onto a machine only when the clipboard does not already hold the token. Copy the token after the block is on disk.

## HIT

ASUS PowerShell. Three tasks are Disabled. The window was closed. The disabled state stays in Task Scheduler.

- SVCT_CloudMine_Background Disabled
- SVCT_CloudMine_DashboardRefresh Disabled
- SVCT_CloudMine_Maintenance Disabled

The first disable of Maintenance returned "There is not enough space on the disk." A later disable took. fsutil volume diskfree C: returned Error 5, Access is denied, because that window was not admin. The free-space number was not required to keep the tasks off.

The same block was mailed from the ASUS (Gmail subject "transfer") and written on the shepherd as ~/cloudmine-disabled-2026-12-08.txt. Linux did not run those lines.

Box-bridge developer user id, kept because he named it: 53717200060.
Account returned by users/me: Timothy Norman, timothy_h_norman@yahoo.com. HTTP 200.

Token file on the shepherd: ~/.config/box/access_token
Size 32. Mode 600. stat printed "32 600".
The morning token expired 2026-12-08 11:50:11 AM EST. It was not used.
The live token expires 2026-12-08 5:35:18 PM EST. Folders and files remain after it dies.

Old inbox id 445099305447 returned HTTP 404 on this token. It is not in this account.

Account root had one folder: My Box Notes, id 445072532549. It was empty, then it received one test file.

Created at the account root:

- edge-inbox 445394601501
- edge-results 445395627630

Local id file, mode 600: ~/box-folders-2026-12-08.txt
The two lines in that file match the two ids above.

Files written through the API:

- shepherd-box-write-ok.txt, file 2642159687997, in My Box Notes. A second write of the same name returned HTTP 409, which means the first file was already there.
- shepherd-edge-inbox-ok.txt, file 2642163301230, in edge-inbox.
- box-folders-2026-12-08.txt, file 2642180019892, size 50, sha1 262709ada37180c71efd9ea803fbb74d36efdb8b, in edge-inbox 445394601501. This one went through ~/box_binary_upload.py.

Uploader:

- Backup: ~/box_binary_upload.py.bak
- Line 4 still reads BOX_ACCESS_TOKEN from the environment.
- Line 16 was changed from parent id "0" to parent id "445394601501".
- The live run used the token file only as the source of that environment variable. The token was not printed.

## VAL

- Three Disabled lines were read back from ~/cloudmine-disabled-2026-12-08.txt.
- Token file stat: 32 600.
- users/me: http 200, Timothy Norman, timothy_h_norman@yahoo.com.
- Root list: count 1, folder 445072532549 My Box Notes.
- My Box Notes before the test write: count 0.
- Folder create: http 201 445394601501 edge-inbox. http 201 445395627630 edge-results.
- Uploader reply named the file and the folder 445394601501. The prompt returned, so the run finished. The on-screen JSON was cut off by the window. That cut-off is display, not a failed write.
- py_compile of ~/box_token_write.py was clean. That helper reads a clipboard. xsel was the only clipboard reader and it saw 0. wl-paste was absent. xclip was absent. The token was written by a silent read, not by xsel.

## MISS

I told him to paste a code block while the developer token was already on the clipboard. He corrected the order: put the block on the machine first, then copy the token. I was responsible for that too.

A later paste into the shepherd included the chat sentences around the code. Bash reported command not found for those sentences. That was not an outside attack. The intact Python still ran. No token was printed.

The uploader still does not read ~/.config/box/access_token when BOX_ACCESS_TOKEN is empty. That edit was not done in this sitting. It does not need the live token.

fsutil free-space was not obtained. Not required for the Disabled state.

## OPEN

- Teach ~/box_binary_upload.py to read ~/.config/box/access_token when the environment variable is empty.
- Do not generate another developer token unless a new upload is named. This one dies at 5:35:18 PM EST.
- edge-results 445395627630 exists and has no test file yet.
- The old id 445099305447 stays retired for this account.

## Six pillars

- Content: three tasks Disabled; Box folders and three files created; uploader parent retargeted.
- Context: Dell is the Pi, ASUS is Windows, iPhone is the eye. Multiplier 3.
- Data: ids and file ids above. Token value withheld.
- Time: 2026-12-08T17:26:29.730385011-05:00. Token expiry 2026-12-08T17:35:18-05:00.
- Semantics: Disabled means the scheduled task will not run. HTTP 201 means created. HTTP 409 means the name was already there. HTTP 404 means that old inbox id is not in this account.
- Validation: stat 32 600, users/me 200, folder creates 201, uploader reply names edge-inbox.

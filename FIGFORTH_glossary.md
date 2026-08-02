# FIG-FORTH Glossary Extracted from ASM Comments

Generated from the word comment lines beginning with `;=` in `FIGFORTH.ASM`.

Format: **Name ( stack picture ) — description**. The glossary is kept in source order.

## Source tag legend

| Tag | Meaning |
|---|---|
| `C` | code primitive |
| `:` | colon definition |
| `#` | constant |
| `U` | user variable |
| `?` | system/support variable or entry |

Suffixes such as `*` and `+` are preserved from the source tag.

Extracted entries: **311**. Entries with review notes: **9**.

## Review notes

These entries had missing or nonstandard stack-picture comments in the ASM source and may deserve a manual pass.

| ASM line | Name | Glossary stack | Note | Raw source comment |
|---:|---|---|---|---|
| 1263 | `mode` | `-- addr` | No explicit stack picture in source comment; inferred address return from defining word. | `mode      for assembler` |
| 1268 | `@PAUSE` | `-- addr` | No explicit stack picture in source comment; inferred address return from defining word. | `@PAUSE    primative for multi-tasking` |
| 2239 | `PAUSE` | `--` | No explicit stack picture in source comment; inferred no net stack effect from definition. | `PAUSE     for multi-tasking` |
| 2244 | `@BOOT` | `-- addr` | No explicit stack picture in source comment; inferred address return from defining word. | `@BOOT     user boot entry` |
| 2249 | `BOOT` | `--` | No explicit stack picture in source comment; inferred no net stack effect from definition. | `BOOT  user boot entry` |
| 3150 | `D=` | `d1 d2 -- f` | Raw comment used "=" in the stack picture; converted to "--" for this glossary. | `D=         ( d1 d2 = f )` |
| 3154 | `D0=` | `d1 d2 -- f` | Raw comment used "=" in the stack picture; converted to "--" for this glossary. | `D0=        ( d1 d2 = f )` |
| 3275 | `COPY` | `blk1 blk2 --` | Raw parenthesized stack picture had no "--"; added trailing "--". | `COPY        ( blk1 blk2 ) copy BLK1 to BLK2` |
| 3291 | `INTCALL` | `? ? ? ? -- ?` | Source comment says four stack items are needed and one is left; names/types not specified. | `INTCALL ( need four stack item leaves one )   MS DOS call` |

## Glossary

| ASM line | Kind | Entry |
|---:|---|---|
| 461 | `C` | `LIT ( -- n )` — push an inline literal |
| 467 | `C` | `EXECUTE ( CFA -- ? )` — executes the word at CFA |
| 473 | `C` | `BRANCH ( -- )` — adds an inline offset to IP |
| 479 | `C` | `0BRANCH ( f -- )` — branch if f is zero |
| 489 | `C` | `(LOOP) ( -- )` — execution time loop code |
| 504 | `C` | `(+LOOP) ( n -- )` — (LOOP) with increment on S1 |
| 510 | `C` | `(DO) ( n2 n1 -- )` — run-time loop initialization |
| 521 | `C` | `I ( -- n )` — leave index value |
| 527 | `C` | `J ( -- n )` — leave 2nd index value  ( drj ) |
| 533 | `C` | `K ( -- n )` — leave 3rd index value   ( drj ) |
| 538 | `C` | `DIGIT ( c n1 -- [n2] f )` — convert c to binary using base n1 |
| 562 | `C*` | `(FIND) ( a1 NFA -- [PFA b] f )` — dictionary search primtive |
| 621 | `C` | `ENCLOSE ( a1 c -- a1 n1 n2 n3 )` — text scanning primitive |
| 668 | `:*` | `EMIT ( c -- )` — char output |
| 675 | `:*` | `KEY ( -- c )` — char input |
| 680 | `C` | `?TERMINAL ( -- f )` — console status |
| 690 | `:*` | `CR ( -- )` — output carriage return/line feed |
| 699 | `C` | `CMOVE ( a1 a2 n -- )` — byte block move |
| 713 | `C` | `U* ( u1 u2 -- ud )` — unsigned mixed multiply |
| 722 | `C` | `U/ ( ud u -- urem uquot )` — unsigned mixed divide |
| 736 | `C` | `AND ( n n -- n )` — bitwise AND |
| 744 | `C` | `OR ( n n -- n )` — bitwise OR |
| 752 | `C` | `XOR ( n n -- n )` — bitwise exclusive OR |
| 760 | `C` | `SP@ ( -- SP )` — push current parameter stack pointer |
| 766 | `C` | `SP! ( ? -- )` — reset parameter stack |
| 773 | `C` | `RP@ ( -- RP )` — push current RP onto parameter stack |
| 779 | `C` | `RP! ( ? -- )` — reset return stack |
| 786 | `C` | `;S ( -- )` — end of screen or run time colon word |
| 800 | `C` | `LEAVE ( -- )` — force loop exit |
| 807 | `C` | `>R ( n -- )` — push parm. stack to return stack |
| 819 | `C` | `R> ( -- n )` — pop return stack to parm. stack |
| 827 | `C` | `R ( -- n )` — top of return stack to parm. stack |
| 832 | `C` | `0= ( n -- f )` — test top of stack for zero |
| 842 | `C` | `0< ( n -- f )` — test top of stack for negative value |
| 852 | `C` | `+ ( n1 n2 -- nsum )` — 16-bit addition |
| 860 | `C` | `D+ ( d1 d2 -- dsum )` — 32-bit addition |
| 871 | `C` | `MINUS ( n -- -n )` — 16-bit two's complement |
| 878 | `C` | `DMINUS ( d -- -d )` — 32-bit two's complement |
| 889 | `C` | `OVER ( n1 n2 -- n1 n2 n1 )` — copy second stack item to top |
| 897 | `C` | `DROP ( n -- )` — throw out top stack item |
| 903 | `C` | `SWAP ( n1 n2 -- n2 n1 )` — exchange top two stack items |
| 910 | `C` | `DUP ( n -- n n )` — duplicate the top stack item |
| 917 | `C` | `2DUP ( n1 n2 -- n1 n2 n1 n2 )` — duplicate the top two stack items |
| 926 | `C` | `+! ( n addr -- )` — add to a memory location |
| 934 | `C` | `TOGGLE ( n addr -- )` — toggle bits at a memory location |
| 942 | `C` | `@ ( addr -- n )` — push memory location to stack |
| 949 | `C` | `C@ ( addr -- b )` — push byte location to stack |
| 957 | `C` | `2@ ( addr -- d )` — fetch 32-bit number |
| 965 | `C` | `! ( n addr -- )` — pop stack to memory - "store" |
| 973 | `C` | `C! ( b addr -- )` — byte store - "see-store" |
| 981 | `C` | `2! ( d addr -- )` — 32-bit store |
| 994 | `C` | `: ( -- )` — begin colon definition |
| 1010 | `:` | `; ( -- )` — end colon definition |
| 1023 | `:` | `NOOP ( -- )` — do nothing - no operation |
| 1028 | `:` | `CONSTANT ( n -- )` — define a symbolic constant |
| 1039 | `:` | `VARIABLE ( n -- )` — define a symbolic variable |
| 1048 | `:` | `USER ( n -- )` — define a user variable |
| 1066 | `#` | `0 ( -- 0 )` — zero |
| 1071 | `#` | `1 ( -- 1 )` — one |
| 1076 | `#` | `2 ( -- 2 )` — two |
| 1081 | `#` | `3 ( -- 3 )` — three |
| 1086 | `#` | `BL ( -- 32 )` — ASCII blank |
| 1091 | `#` | `C/L ( -- 64 )` — characters per line |
| 1096 | `#` | `FIRST ( -- addr )` — address of lowest disk buffer |
| 1101 | `#` | `LIMIT ( -- addr )` — last available memory address + 1 |
| 1106 | `#` | `B/BUF ( -- 1024 )` — size of disk buffers in bytes |
| 1111 | `#` | `B/SCR ( -- 1 )` — number of disk buffers per screen |
| 1119 | `:` | `+ORIGIN ( n -- addr )` — word for accessing data in low memory |
| 1129 | `U` | `S0 ( -- addr )` — parameter stack base |
| 1134 | `U` | `R0 ( -- addr )` — return stack base |
| 1139 | `U` | `TIB ( -- addr )` — Terminal Input Buffer address |
| 1144 | `U` | `WIDTH ( -- addr )` — maximum length of word names |
| 1149 | `U` | `WARNING ( -- addr )` — switch for error processing: 0, 1, -1 |
| 1154 | `U` | `FENCE ( -- addr )` — pointer to protected dictionary |
| 1159 | `U` | `DP ( -- addr )` — top address used in dictionary |
| 1164 | `U` | `VOC-LINK ( -- addr )` — pointer to top vocabulary |
| 1173 | `U+` | `@KEY ( -- addr )` — CFA of function to do character input |
| 1178 | `U+` | `@EMIT ( -- addr )` — CFA of function to do character output |
| 1183 | `U+` | `@CR ( -- addr )` — CFA of function to output newline |
| 1188 | `U+` | `@BLKRD ( -- addr )` — CFA of function to read one block |
| 1193 | `U+` | `@BLKWRT ( -- addr )` — CFA of function to write one block |
| 1198 | `U` | `BLK ( -- addr )` — current block, 0 if terminal |
| 1203 | `U` | `IN ( -- addr )` — current character in input stream |
| 1208 | `U` | `OUT ( -- addr )` — count of characters output |
| 1213 | `U` | `SCR ( -- addr )` — current screen |
| 1218 | `U` | `OFFSET ( -- addr )` — number of lowest block to be used |
| 1223 | `U` | `CONTEXT ( -- addr )` — current vocabulary for execution |
| 1228 | `U` | `CURRENT ( -- addr )` — current vocabulary for definitions |
| 1233 | `U` | `STATE ( -- addr )` — current interpreter state |
| 1238 | `U` | `BASE ( -- addr )` — current number base for i/o |
| 1243 | `U` | `DPL ( -- addr )` — Decimal Point Locator |
| 1248 | `U` | `CSP ( -- addr )` — temporary storage for Current SP |
| 1253 | `U` | `R# ( -- addr )` — current editing cursor location |
| 1258 | `U` | `HLD ( -- addr )` — text pointer used in number formatting |
| 1263 | `U` | `mode ( -- addr )` — for assembler |
| 1268 | `U` | `@PAUSE ( -- addr )` — primative for multi-tasking |
| 1277 | `C` | `1+ ( n -- n+1 )` — increment the top stack item |
| 1284 | `C` | `2+ ( n -- n+2 )` — add 2 to the top stack item |
| 1292 | `C+` | `1- ( n -- n-1 )` — decrement the top stack item |
| 1299 | `C+` | `2- ( n -- n-2 )` — subtract 2 from the top stack item |
| 1307 | `:` | `HERE ( -- addr )` — next available dictionary location |
| 1312 | `:` | `ALLOT ( n -- )` — reserve n bytes in the dictionary |
| 1317 | `:` | `, ( n -- )` — compile n into the dictionary |
| 1323 | `:` | `C, ( b -- )` — compile a byte into the dictionary |
| 1329 | `C` | `- ( n1 n2 -- n1-n2 )` — 16-bit subtraction |
| 1337 | `:` | `= ( n1 n2 -- f )` — test top two items for equality |
| 1342 | `C` | `< ( n1 n2 -- f )` — test for top number > second number |
| 1358 | `:` | `> ( n1 n2 -- f )` — test for second item > top of stack |
| 1363 | `:` | `U< ( u1 u2 -- f )` — unsigned test for top > next item |
| 1374 | `:` | `D< ( ud1 ud2 -- f )` — 32 BIT Digned test  item |
| 1389 | `:` | `DU< ( ud1 ud2 -- f )` — 32 BIT unsigned test  item |
| 1404 | `C` | `ROT ( n1 n2 n3 -- n2 n3 n1 )` — bring the third stack item to top |
| 1413 | `:` | `SPACE ( -- )` — output a blank |
| 1418 | `:` | `-DUP ( n -- n [n] )` — duplicate the top number if it isn't 0 |
| 1426 | `:` | `TRAVERSE ( addr1 n -- addr2 )` — move across a fig-FORTH name field |
| 1436 | `:` | `LATEST ( -- NFA )` — return the top NFA in CURRENT |
| 1441 | `:` | `LFA ( PFA -- LFA )` — convert a PFA to LFA |
| 1447 | `:` | `CFA ( PFA -- CFA )` — convert a PFA to CFA |
| 1452 | `:*` | `NFA ( PFA -- NFA )` — convert a PFA to NFA |
| 1469 | `:*` | `PFA ( NFA -- PFA )` — convert a NFA to PFA |
| 1481 | `:` | `!CSP ( -- )` — save SP at CSP |
| 1487 | `:` | `?ERROR ( f m -- )` — issue error message m if f is TRUE |
| 1497 | `:` | `?COMP ( -- )` — issue a message if not compiling |
| 1504 | `:` | `?EXEC ( -- )` — issue a message if not executing |
| 1511 | `:` | `?PAIRS ( n1 n2 -- )` — issue a message if n1 <> n2 |
| 1518 | `:` | `?CSP ( -- )` — issue a message if SP <> (CSP) |
| 1525 | `:` | `?LOADING ( -- )` — issue a message if not loading |
| 1532 | `:` | `COMPILE ( -- )` — compile the following word at run time |
| 1539 | `:` | `[ ( -- )` — suspend compilation to do calculations |
| 1544 | `:` | `] ( -- )` — resume compilation after [ |
| 1550 | `:` | `SMUDGE ( -- )` — make the latest definition unFINDable |
| 1557 | `:` | `HEX ( -- )` — set the current number base to 16 |
| 1563 | `:` | `DECIMAL ( -- )` — set the current number base to 10 |
| 1569 | `:` | `(;CODE) ( -- )` — run time code for ;CODE |
| 1580 | `:` | `;CODE ( -- )` — end colon compilation, start CODE |
| 1593 | `:` | `<BUILDS ( -- )` — define compile time behavior |
| 1603 | `:` | `DOES> ( -- )` — define run time behavior |
| 1625 | `:` | `COUNT ( addr -- addr+1 n )` — prepare to type a string |
| 1630 | `:` | `TYPE ( addr n -- )` — output n characters beginning at addr |
| 1643 | `:` | `-TRAILING ( addr n1 -- addr n2 )` — adjust addr/n to avoid trailing blanks |
| 1657 | `:` | `(.") ( -- )` — run time code for ." |
| 1665 | `:` | `." ( -- )` — print the following string |
| 1678 | `:` | `EXPECT ( addr n -- )` — input up to n characters to addr |
| 1711 | `:` | `QUERY ( -- )` — EXPECT 80 characters to TIB |
| 1718 | `:` | `<nul> ( -- )` — 0 in input: resets interpreter |
| 1737 | `C` | `FILL ( addr n c -- )` — fill n bytes at address with c |
| 1749 | `:` | `ERASE ( addr n -- )` — fill n bytes at addr with 0's |
| 1754 | `:` | `BLANKS ( addr n -- )` — fill n bytes at addr with blanks |
| 1759 | `:` | `HOLD ( c -- )` — insert char in formatted output |
| 1766 | `:` | `PAD ( -- addr )` — returns addr of the text output buffer |
| 1772 | `:` | `WORD ( c -- )` — get a word delimited by char to HERE |
| 1789 | `:` | `(NUMBER) ( d1 addr1 -- d2 addr2 )` — ASCII to binary conversion primitive |
| 1806 | `:` | `NUMBER ( addr -- d )` — convert string at addr to 32-bit number |
| 1827 | `:` | `-FIND ( -- [PFA b] f )` — search dictionary for next input word |
| 1838 | `:` | `(ABORT) ( -- )` — error function when WARNING is -1 |
| 1843 | `:` | `ERROR ( n -- [IN BLK] )` — system error handler - n is line no. |
| 1859 | `:` | `ID. ( NFA -- )` — print dictionary name field |
| 1877 | `:*` | `CREATE ( -- )` — create a dictionary header |
| 1912 | `:` | `[COMPILE] ( -- )` — compile an otherwise immediate word |
| 1919 | `:` | `LITERAL ( n -- )` — compile n to be used at run time |
| 1927 | `:` | `DLITERAL ( d -- )` — compile d to be used at run time |
| 1935 | `:` | `?STACK ( -- )` — check if the stack is out of bounds |
| 1947 | `:` | `INTERPRET ( -- )` — outer text interpreter |
| 1967 | `:` | `IMMEDIATE ( -- )` — mark the latest word to be executed |
| 1974 | `:` | `VOCABULARY ( -- )` — define a new vocabulary |
| 1986 | `:` | `FORTH ( -- )` — FORTH vocabulary header |
| 1994 | `:` | `DEFINITIONS ( -- )` — set CURRENT to CONTEXT |
| 2000 | `:` | `( ( -- )` — begin a comment ended by ')' |
| 2005 | `:` | `QUIT ( -- )` — halt execution, reset interpreter |
| 2018 | `:` | `ABORT ( -- )` — clear stacks and begin execution |
| 2034 | `:` | `WARM ( -- )` — empty disk buffers and abort |
| 2057 | `:*` | `COLD ( -- )` — full initialization and restart |
| 2088 | `C` | `S->D ( n -- d )` — convert a 16-bit number to 32-bits |
| 2101 | `:` | `+- ( n1 n2 -- n3 )` — apply the sign of n2 to n1 |
| 2109 | `:` | `D+- ( d1 n -- d2 )` — apply the sign of n to d1 |
| 2117 | `:` | `ABS ( n1 -- n2 )` — take the absolute value of n1 |
| 2122 | `:` | `DABS ( d1 -- d2 )` — take the absolute value of d1 |
| 2127 | `:` | `MIN ( n1 n2 -- n )` — return the smaller of n1 and n2 |
| 2134 | `:` | `MAX ( n1 n2 -- n )` — return the larger of two numbers |
| 2142 | `:` | `M* ( n1 n2 -- d )` — mixed multiplication |
| 2150 | `:` | `M/ ( d n1 -- nrem nquot )` — mixed division |
| 2160 | `:` | `* ( n1 n2 -- n1*n2 )` — 16-bit signed multipication |
| 2165 | `:` | `/MOD ( n1 n2 -- nrem nquot )` — 16-bit signed division with remainder |
| 2171 | `:` | `/ ( n1 n2 -- nquot )` — 16-bit signed division |
| 2176 | `:` | `MOD ( n1 n2 -- nrem )` — 16-bit modulo division |
| 2181 | `:` | `*/MOD ( n1 n2 n3 -- nrem nquot )` — scale n1 by the ratio of n2 to n3 |
| 2187 | `:` | `*/ ( n1 n2 n3 -- nquot )` — scale n1 by the ratio of n2 to n3 |
| 2192 | `:` | `M/MOD ( ud1 u -- urem udquot )` — mixed unsigned scaler |
| 2199 | `:` | `(LINE) ( l s -- addr count )` — convert a line/screen to addr/count |
| 2210 | `:` | `.LINE ( n1 n2 -- )` — type line n1 in screen n2 |
| 2215 | `:` | `MESSAGE ( n -- )` — type error message n |
| 2239 | `:` | `PAUSE ( -- )` — for multi-tasking |
| 2244 | `?` | `@BOOT ( -- addr )` — user boot entry |
| 2249 | `:` | `BOOT ( -- )` — user boot entry |
| 2265 | `C*` | `XBYE ( ? -- ? )` — exit FORTH |
| 2283 | `C*` | `(KEY) ( -- c )` — read console primitive |
| 2291 | `C*` | `(EMIT) ( c -- )` — console char. output primitive |
| 2299 | `C*` | `(CR) ( -- )` — console newline primitive |
| 2323 | `?` | `USE ( -- addr )` — pointer to disk buffer to use next |
| 2328 | `?` | `PREV ( -- addr )` — pointer to disk buffer last accessed |
| 2333 | `#` | `#BUFF ( -- n )` — total number of block buffers |
| 2338 | `?` | `DISK-ERROR ( -- addr )` — status of last disk operation |
| 2343 | `?*` | `PRINTER ( -- addr )` — flag controlling printer |
| 2352 | `:+` | `BLOCK-READ ( addr blk -- )` — read one block to addr |
| 2357 | `:+` | `BLOCK-WRITE ( addr blk -- )` — write one block from addr |
| 2362 | `:*` | `+BUF ( addr1 -- addr2 )` — advance addr to next buffer |
| 2372 | `:` | `UPDATE ( -- )` — mark PREV buffer to be saved |
| 2380 | `:*` | `EMPTY-BUFFERS ( -- )` — wipe out disk buffers |
| 2396 | `:+` | `SAVBUF ( addr -- )` — saves buffer at addr if updated |
| 2410 | `:+` | `SAVE-BUFFERS ( -- )` — flush buffers but don't empty |
| 2418 | `:*` | `BUFFER ( n -- addr )` — assign an available buffer to block n |
| 2434 | `:*` | `BLOCK ( n -- addr )` — get block n |
| 2457 | `:*` | `R/W ( addr blk f -- )` — block read/write, f=1=write, f=2=read |
| 2467 | `:*` | `FLUSH ( -- )` — empty buffers, saving changed ones |
| 2476 | `:` | `LOAD ( n -- )` — interpret screen n |
| 2488 | `:` | `--> ( -- )` — continue with next screen |
| 2500 | `:` | `' ( -- PFA )` — find next input word in dictionary |
| 2510 | `:*` | `FORGET ( -- )` — chop off the top of the dictionary |
| 2527 | `:` | `BACK ( target -- )` — compile a backward branch offset |
| 2533 | `:` | `BEGIN ( -- HERE 1 )` — starting point of looping structures |
| 2539 | `:` | `ENDIF ( addr 2 -- )` — end of IF..ELSE..THEN structure |
| 2547 | `:` | `THEN ( addr 2 -- )` — synonym for ENDIF |
| 2552 | `:` | `DO ( -- HERE 3 )` — start of DO..LOOP structure |
| 2558 | `:` | `LOOP ( addr 3 -- )` — end of DO..LOOP structure |
| 2565 | `:` | `+LOOP ( addr 3 -- )` — end of DO..+LOOP structure |
| 2572 | `:` | `UNTIL ( addr 1 -- )` — end of BEGIN..UNTIL loop |
| 2579 | `:` | `END ( addr 1 -- )` — synonym for UNTIL |
| 2584 | `:` | `AGAIN ( addr 1 -- )` — end of BEGIN..AGAIN infinite loop |
| 2591 | `:` | `REPEAT ( addr 1 -- )` — end of BEGIN..WHILE..REPEAT structure |
| 2600 | `:` | `IF ( -- 2 )` — conditional branch structure |
| 2607 | `:` | `ELSE ( addr 2 -- HERE 2 )` — optional part of IF..ELSE..THEN |
| 2617 | `:` | `WHILE ( addr 2 -- HERE 4 )` — conditional loop BEGIN..WHILE..REPEAT |
| 2625 | `:` | `SPACES ( n -- )` — type n spaces |
| 2636 | `:` | `<# ( -- )` — begin number formatting |
| 2647 | `:` | `#> ( d -- addr count )` — end number formatting |
| 2655 | `:` | `SIGN ( n d -- d )` — places a '-' in output if n < 0 |
| 2663 | `:` | `# ( d1 -- d2 )` — convert one digit of d1 to ASCII |
| 2675 | `:` | `#S ( d1 -- 0. )` — process all significant digits of d1 |
| 2684 | `:` | `D.R ( d n -- )` — print d right-aligned in n columns |
| 2695 | `:` | `.R ( n1 n2 -- )` — print n1 right-aligned in n2 columns |
| 2701 | `:` | `D. ( d -- )` — print a 32-bit number |
| 2707 | `:` | `. ( n -- )` — print a 16-bit number |
| 2712 | `:` | `? ( addr -- )` — print the value at addr |
| 2717 | `:` | `U. ( u -- )` — print an unsigned 16-bit number |
| 2722 | `:` | `VLIST ( -- )` — print the words in CONTEXT vocabulary |
| 2742 | `:` | `LIST ( n -- )` — list screen n, as 16 lines of 64 chars |
| 2811 | `#` | `FENTRY ( -- adr )` |
| 2816 | `C` | `FRESET ( -- )` |
| 2822 | `C` | `FERR ( 8b -- )` |
| 2829 | `:` | `FRETRY ( -- n )` |
| 2835 | `?` | `MEDIA ( -- adr )` — storage media  0=1440k disk, 1=320k |
| 2840 | `?` | `DENSITY ( -- adr )` |
| 2844 | `?` | `DRIVE ( -- adr )` |
| 2848 | `?` | `TRACK ( -- adr )` |
| 2852 | `?` | `HEAD ( -- adr )` |
| 2856 | `?` | `SEC ( -- adr )` |
| 2860 | `:` | `F-CALC ( sec -- )` |
| 2880 | `:` | `F-R/W ( addr command BLK -- )` — ( 2=read, 3=write) |
| 2899 | `:` | `F-RD ( addr blk# -- )` |
| 2904 | `:` | `F-WR ( addr blk# -- )` |
| 2909 | `:` | `FCB0 ( -- addr )` — address of FreeDos fcb |
| 2914 | `:` | `ERRMSGS ( -- addr )` — address of error messages |
| 2925 | `:` | `MSG ( n -- )` — print error message from memory |
| 2931 | `:` | `.CPU ( -- )` |
| 2942 | `C+` | `@L ( off seg -- n )` — intersegment fetch operator |
| 2952 | `C+` | `!L ( n off seg -- )` — intersegment store operator |
| 2968 | `C+` | `C@L ( off seg -- b )` — intersegment byte fetch |
| 2979 | `C+` | `C!L ( b seg off -- )` — intersegment byte store |
| 2995 | `C+` | `CMOVEL ( off-from seg-from off-to seg-to count -- )` |
| 3011 | `C+` | `CS@ ( -- seg )` — get FORTH's segment |
| 3017 | `C` | `MATCH ( addr1 n addr2 n -- f addr3 )` — string search primtive |
| 3057 | `C+` | `PICK ( n -- n )` |
| 3066 | `C+` | `<CMOVE ( from to n -- )` — move from high mem towards low. |
| 3088 | `:` | `ROLL ( n -- m )` — remove nth element from stack to top |
| 3095 | `C+` | `2DROP ( d -- )` |
| 3102 | `C+` | `2SWAP ( d1 d2 -- d2 d1 )` |
| 3115 | `C+` | `2OVER ( d1 d2 -- d1 d2 d1 )` |
| 3124 | `:` | `2ROT ( d1 d2 d3 -- d2 d3 d1 )` |
| 3130 | `C` | `TUCK ( n1 n2 -- n2 n1 n2 )` |
| 3139 | `C` | `NIP ( n1 n2 -- n2 )` |
| 3146 | `:` | `D- ( d1 d2 -- d3 )` |
| 3150 | `:` | `D= ( d1 d2 -- f )` |
| 3154 | `:` | `D0= ( d1 d2 -- f )` |
| 3158 | `:` | `UD. ( d -- )` |
| 3162 | `:` | `ARRAY ( n -- adr )` — n ARRAY name     name |
| 3172 | `:` | `MATRIX ( m n -- adr )` — m n ARRAY name     name |
| 3187 | `:` | `2ARRAY ( n -- adr )` — n 2ARRAY name     name |
| 3199 | `:` | `2MATRIX ( m n -- adr )` — m n 2ARRAY name     name |
| 3215 | `:` | `2CONSTANT ( -- d )` — d 2CONSTANT name     name |
| 3220 | `:` | `2VARIABLE ( -- adr )` — d 2VARIABLE name   name |
| 3225 | `:` | `DEPTH ( -- n )` |
| 3230 | `:` | `.S ( -- )` |
| 3237 | `:` | `TEXT ( c -- )` — move following text until-c to pad |
| 3243 | `:` | `T ( n -- )` — display line-n of SCR |
| 3249 | `:` | `P ( -- )` — move line from PAD to SCR-line-n |
| 3255 | `:` | `L ( -- )` — display SCR |
| 3259 | `:` | `U ( -- )` — move line from pad to next sceen line |
| 3263 | `:` | `N ( -- )` — increment SCR |
| 3267 | `:` | `B ( -- )` — decrement SCR |
| 3271 | `:` | `WIPE ( -- )` — CLEAR SCREEN |
| 3275 | `:` | `COPY ( blk1 blk2 -- )` — copy BLK1 to BLK2 |
| 3283 | `:` | `CAPSLOCK ( -- )` |
| 3291 | `:` | `INTCALL ( ? ? ? ? -- ? )` — ( need four stack item leaves one )   MS DOS call |
| 3321 | `:` | `SYSCALL ( n n -- )` — MSDOS system call |
| 3337 | `:` | `FCB ( -- a )` — for MSDOS stuff |
| 3343 | `:` | `MAKE-FCB ( -- )` — for MSDOS stuff |
| 3387 | `:` | `FORTH-BLOCKS ( -- )` — Forth takes over all I/O complete now ROM based |
| 3394 | `:` | `DOS-BLOCKS ( -- )` — use MSDOS to read files etc. |
| 3404 | `:` | `SAVE-FORTH ( -- )` — Save the current snapshot |
| 3424 | `C+` | `(XOF) ( n1 n2 -- [n1] )` — primitive compiled by CASE..OF |
| 3448 | `:` | `TASK ( -- )` — word to mark the end of the dictionary |

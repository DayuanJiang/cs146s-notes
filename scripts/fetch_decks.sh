#!/bin/bash
# Download the slide decks as PDF into src/lectureNN/, all at once. Needs the course newsletter subscription first.
cd "$(dirname "$0")/../src" || exit 1
get() { mkdir -p "lecture$1"; curl -sL --max-time 90 -o "lecture$1/lecture$1.pdf" "$2"; echo "lecture$1 $(head -c 5 "lecture$1/lecture$1.pdf") $(stat -c %s "lecture$1/lecture$1.pdf")"; }
G=https://docs.google.com/presentation/d
get 01 "$G/1uztIhjHAG6O_9QOD1N_3wdhwhABml1fANXEN2dGwdbg/export/pdf" &
get 02 "$G/1RZu-p18Qybbgm8WVP2RH04ESc4Bn377B-T9j5-TBFdQ/export/pdf" &
get 03 "$G/17brqoQQZHF3K82WgYaV6urAV3Q7iIwyGUBYRvSuY8QY/export/pdf" &
get 04 "$G/1q2cB1a7P4XsR0UJqE0RmtZFeggNOLdPaSnOpbBVewHA/export/pdf" &
get 05 "$G/15bPu5c-i8D8McTh6l7SpUPk2n9M_Y-CdDQLfyzL8RD8/export/pdf" &
get 06 "https://drive.google.com/uc?export=download&id=1b8WiBk_lcB3ue-jZMLijSUMLj6SDiF6Z" &
get 07 "$G/152VaUifBKH4T6hxd6fCKKM9kJTSAuBmkF8zSYwuTYAo/export/pdf" &
get 09 "$G/1yCxocmUrGIN7IrC42WB6NW08PtYYFLe1ombDj3Ay6_8/export/pdf" &
get 10 "https://drive.google.com/uc?export=download&id=1Nbi1QEdiLXFBFAu1lRKkTkd85QRGpWOx" &
get 11 "$G/1u8WYtFj0O9yc4H4JX9D4URYKhDzvrAGKLzn38DXSrak/export/pdf" &
get 14 "$G/1R8Pr3RNAFQiw8mHKbXopOhxi_h9zuEeUKrJkxCZ5Fio/export/pdf" &
get 16 "$G/1hxlLspHQ2WOs2tZmCN3gdDi7dfbbRorxzPr65HyyE6Y/export/pdf" &
get 18 "$G/1_IFHgkackR6CIrV-emKKN65FD-1GJxvT0fmifVgSf-8/export/pdf" &
get 19 "$G/1aNInh2nx8cvw5hy3qW6Nt3RfKoiw2oIMXml9min_H5I/export/pdf" &
wait
# lecture15 is a web deck: https://off-the-laptop.rajesh.workers.dev

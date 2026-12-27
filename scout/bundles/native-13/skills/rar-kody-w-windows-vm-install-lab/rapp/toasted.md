---
name: "rar-kody-w-windows-vm-install-lab"
description: "Runs an allowlisted Hyper-V Windows 11 lab for repeatable RAPP installer release testing with an embedded, hash-verified toolkit."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/windows_vm_install_lab_agent", "rar_sha256": "fc726fa63a72e17477e2358af45d9ee652adf5496439df752362372f3b58f9af", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "RAPP Community", "tags": ["windows", "hyper-v", "installer", "testing", "automation"]}
---

Control the local Hyper-V release lab for the RAPP Windows installer.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "Lab operation to start or inspect.",
      "enum": [
        "build_base",
        "cleanup",
        "download_iso",
        "full",
        "setup",
        "status",
        "test"
      ],
      "type": "string"
    },
    "older_than_days": {
      "description": "Retention threshold for cleanup. Default 14.",
      "maximum": 365,
      "minimum": 1,
      "type": "integer"
    },
    "run_id": {
      "description": "Run ID returned by a prior operation. Used by status.",
      "type": "string"
    },
    "scenarios": {
      "description": "Optional scenario subset for test or full.",
      "items": {
        "enum": [
          "fresh",
          "preinstalled",
          "rerun",
          "upgrade"
        ],
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "action"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `windows_vm_install_lab_agent.py` and embedded as the fenced Python below (sha256 fc726fa63a72e174…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `windows_vm_install_lab_agent.py` first:

```bash
python3 windows_vm_install_lab_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 windows_vm_install_lab_agent.py   # or on stdin
python3 windows_vm_install_lab_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/windows_vm_install_lab_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/windows_vm_install_lab_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/windows_vm_install_lab_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""Control the local Hyper-V release lab for the RAPP Windows installer."""

import base64
import ctypes
import hashlib
import io
import json
import os
import re
import subprocess
import uuid
import zipfile
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

try:
    from agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    class BasicAgent:
        def __init__(self, name, metadata):
            self.name = name
            self.metadata = metadata


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/windows_vm_install_lab_agent",
    "version": "1.0.0",
    "display_name": "Windows VM Install Lab",
    "description": (
        "Runs an allowlisted Hyper-V Windows 11 lab for repeatable RAPP "
        "installer release testing with an embedded, hash-verified toolkit."
    ),
    "author": "RAPP Community",
    "tags": ["windows", "hyper-v", "installer", "testing", "automation"],
    "category": "devtools",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "external_prereqs": [
        "Windows 11 Pro, Enterprise, or Education",
        "Administrator access and Hyper-V capable hardware",
        "At least 100 GB of free disk space",
    ],
    "example_call": {"args": {"action": "status"}},
}


_VM_LAB_BUNDLE_SHA256 = (
    "b729b69e3240ef0edf63104a06d91fe48ac8ecd803e10b9fcba142b8170b6ee6"
)
_VM_LAB_BUNDLE_B85 = (
    "P)h>@6aWAK2mk;8AyAuA@CGOX006xM000vJ002X5WnpqHQekj#R&7jSVlHrVF<nzjZ<|06z9aD;R)_<%2FdE<V98QkyN^^(j39Cj"
    "6jf^&%r>x#c9%p}oB!Tf9<E((4ByOrk0D(*MGg8B;|1eKFX`G=NUf4ebafF)k%LlXNn9;E@H5+Lsici(TLhm}X^BmlyQPO%2#q*r"
    "v-lCyw%s>ab7muMPit0C4Kd|M@a8k}?&AkPOBvUhyQ>S34;AGbdNP~l?`_MsE!#>!2MI37^_?hy1bdK*2~M^+NNL-"
    "0KT9d(D%V(yB$Ob5=U_M_TC|RB-"
    "8M!_fZbgU#QQE74<f27;zmi5OV;Y1v~%VgwyK#sJ_)`EnS<f5QVMW{L3}&4Aor`>7=p`ddJ>&c{1t}p*uNcW!DPqe3&QhGi?T#`x"
    "<UF6tbuH?xEC+sswj+bFSs@W9dIQy;u#8Ty778P+~-D(8~1nQ4|%LmbFe%7f?Si|gV*lQ@SZkkSIwS)I1-"
    "r!H9Z7x91>7ooIz^|)Hr9TAQ;Jx6t7Umt}xLQFXEBu${S^eamUq+q)DIuS~PeSObL#fb`tN1*0)D4B&?|dWd3SfCBD(TA|7fWj1w"
    "cppE$D;>rpaXVt93W2Hy*sVNSgtL}`j~#;YhI=mN4O1uKX2kqo}5C&xd}?uE#X_rWj8#SvUcA=8$BJ;SmoSzLsc_r^|862#-"
    "wY5e8FF}k<Q|3<&|ZrE1Zs=QNLG@?&0yBX=OhY-vkH{>yt<MSy@qx(630Z>Z=1QY-O00;m803lEtl4#?M0{{R}2LJ#T0000-"
    "Wppi4VQ_F)X>Me1cXLT|Z!U0iF?CeiZW>7teMjOSN(fmXxd%gRuNDdIa*ItwY|BHEmApK3dJ5Cop6*dkj{#-"
    "#?^`_=ZrSiKO!w5~)TvYTGL9pKZX|Ui^=qrWtk)85dEBbkfPOEjvvj{~&iU78V;l^iG3o#P%#-"
    "AEOm~gTGrLb#dYiR#N!sspUQG~7VNGgQE)XW}tTsyOe>#8or;G-"
    "@ckiydx4&HoCFpduy}tVWLS)Ki76+(VmR<;xX=itXEd43hd#Uh&$LJG&p#sb%?RKZyp-rqzar(wp#+@{p^=|HaERV;wx7UG8%^}!"
    "EI<a0hheBZD4nA`!P^Wlq_TE^5^;)}LtJgwwEF>(#eKZjQ`;0avPndIusjJtTQ)`VK3Loyt;tDNlk)sWrNgDOqEKZDdjJz|2(E4D"
    "cW>4I$q4^Ys!pg+uoHzD#2T2-t8*N}EjCxJ3pv5#9{i=XAd@o9HYil-?Izb^<J7B-"
    "C2fiW#!Qz|54be<~2qnAF?ZSayz`ZZfU7Q9~(hm=+srb%hUMzP+kw;J1=fxeXlvGKI%&8v}X;C<1cjR=$LlGz#b3rH?zHfzj{`JK"
    "2B*tDEWKD8*lB?3AQF#aDy$=|3EmzdCpKQLRMw7t<ZrIFW4Eb}hOArpZieA9~!T1**Gshk>rK(mH`q}s78DsN?W$YqOmHQHok<;k"
    "}Bs-E8gjB3{YBx68Nu6QYg}pRd3vxT)^Dpf^gr>->DmyhcF=dIsUj?|uvos{y!snv!3PO|RrLz^6ivE-lg&Y{ONJ9%Z)f<bDTA80"
    "kiIQ;=1D&bA3F+dbPkxOQsdCch!*DVEYql6aPNu*#!qp!Bk+Lh1&ca8a7p)ABz$3#5XnNOqS%6#VK=^q*3G21%WBn-pJ|5aq06Ip"
    ";Cd8-IMX7r=Rx?>lz>3nAtma`Vvr-2Bb1+B!>K&DX>$}nUpiasX2)(aJrjTje()2ov)DF^^E7gZ)>m{bJ%YOfv7G-"
    "oAxdYw1(Ixb#+jpaKI-BX5_ik<pTg!v<gL2Q)HJs{$)`NOAmRO4+ydRQ7JMd<CZIu!!#*48Lt+i<RX9@m*dgwkm;Y}vA4i_>;!bm"
    "p{W)mz-n6L0w!!+83Un!--Z*U}n91)y;-"
    "1F(rqaAJBGlL@{$`nQ6Cq@MsIWb?TTFjT#htx}Wrb(8MU%wIIhvBPeIv&O&M(VZy08mQ<1QY-"
    "O00;m803lFVJ$&Ne3IG7c9smFs0000<ZfSIBVQgu7Wi3)+aBx;_OkrX!aC0%GSy@x#ND_W0g8xvf@D6qi61KtMW}_oUzQ8kJJhp+"
    "^1%fS0Wn0~nN+Xp3&ouvivksjY_pv+xD&<vKnO|m>?z*1s64r5i+wqsx+QaTnfJ5w6cXtr{+(j&e^@qv@o=+%c=p)j4r}q;a1UDY"
    "6Y5OI*G5oQd0K1&BLj0%G>uG<|ySg-oqx<xEWM1~)vSRBq32#UkIn?Lu4WrRAj^3f0u5hz;%*o7Fz1L}e7?}O$hm+=@)o=Cct$w%"
    "PZypZX_5NY~uy<T<4cd*vX0O|99G|q0+JkQUL!*5(s2?45-"
    "YB?=EZgyx*P+<Nim@O%Jvi_p+ciAL3TZ?a%&@3;VAE&crPw}**4~`D(E*j526-"
    "U|$L)64>~!kKt$MwlfAgNcY)4JtXdKr&&29?}JpRz=GzTBdy4gLfxBIPT{bbNQIqV&^+jX;b(mZONn1jYKY`Wb(?wIZ4MyBD}Vb<"
    "!QGX3lX(rugGDE;MEBieV#6J~H4yF0bro!y-&Vfqw|w%8@L3DT3Zy1<M?Y<H*94?`N77H1iUWI;mWTZHdu%4neN?hL(vhD-"
    "<U*d?g?D|LK*jM)lR#?z@4Isp?wrls*^1d-R!YDgc@&?4N1MeGatXa*{E)Ak(S0Y_p+L-"
    "e=YLB+9&&m6V}&398`#UcD}q>*XdLa@{4XsD<jPEXGW>&78i%c?acBgh5vh&=08^H0QL=zVeNLN(Q|WQByqp`R0J45Ohxp)RRzF|"
    "QLlE|X+nVPT^n_qE`Q-"
    "($*%J`SlxqR0%Fu?Geu?vVMMM%xW`V^XwiPuoL3Bl*Udkif+jslwtu+Pl~GYVZyo$~w7ICKycR=QPGq^h`rLJp$|oD?BFxF!0>6$"
    "zr*3K7ICl8vGeXEPi@^S^s5ry1oA3?EKf?E-pvo-zU@A_08=c|Nc+&@Tdi8`ax5|=4*(r;yLi8y9d;)E0WM(7EZext^-"
    "DwAr4k+Lz+2?y*UZbh);wQ!KvMlK;$Mz&cbzKej?I<!02%0RcV8wd_@b#$FBR9zUM>%jZ%@XiFLvNFi`&lA&-"
    "<a^aVj!_p!A~cJ+7WxVy?D`e*iNTo8ZBRuAa4cyuCF{&Au-XzGxh1*+;kWK#8QmegvA)toAy<+c2F*eayY0Ir1u!xj%P<V2wU&)5"
    "lxjTl81^%u@E4hcG62PD*Q46V3*tRj-1;V;!pho+Ax1nt6cQ&5!4{TDb#fg;p(thKg}w9Yz!7%P$u1S6_$4u8OuF7-"
    "Tc42PInfm4;UEzF9d$d)GQHmwOwi8Wu{wz22wHi?jB;;RxQSy4b%*tW1|L>rmEs=h#16p@QH6(O};BxXgbCK4eHnx6qf^z5yc#8t"
    "|rRKCZiUZ;Ej#KLBX#wo*4kJKJeK%c?yE8@DmPK)|BN0Zn$Bc$JAhasKg+-w!bNKZC=0m%VoWNKxKYe-XjBQL<1s5JWU)P>@y617"
    "6P6@W5&*YSpa#4s<IPyr5`k5>T)D!}aNI%32FVq!Z?_C{6CGK5ty9mt^6Y3Bf<r}xvV!R*$Y^zSc|PUT+J6EvFLt0I>~Va@1EiNl"
    "`63^2#&;y@_j_~Bvb1dx_UXf!mW0}P~w<Y;&v!v<j$yI=Y~BO#Q#h<xeWu_aGDg%<@anN$SK`zT}DN1!BS%)^ZVh#C7f+N<Pkt?i"
    "-2qP@hnJtG0bii_7YX3EbTFCn)t<XQp*X}$xw9Xd~BggxH4+zqb`jvlf{;Qw)=suF1kgfM2I<Mn;Js@-"
    "e3hf^K^QkYUbp7z9(E`;aw=()ZL@m5KlhM+J8ApsJXp+>!a)+u|@WXL5r5^vF22Q4^t9-u*Frs}_^|AGZ5T$SpbC-"
    "*hs4lU?9K#jA`K59Uv0D&M2KViqkbC+a3T|njJh%a}hj`B*J26hMPrGDkRjt_s;g4k>tn7XPKy6L(gF@#D5$v8>u{)j3I>_$ZSLM"
    "b#LV;M*UsaoIXHrZKVaT&48Pg=hE|LsEZ*N9G}b(x-$t#@-u-3MiWp{PfM*u+j;mbQOWhjUc7ca@`=X<2YI5NugR;o*h-"
    "$mLzjrq(f8lCAB+A>l*K5N#dk_XzKQ)QMeC3%h3_je|?MtcwSL5xIF(DEyK3Hb&7G>5SVIwE4LP=FylAdr~RV$)BjW@7G*&qAW^}"
    "&$R6yuuIWpUP>BO3f&zbQ?(NC2?H=WX+84UyI)-"
    "D0tYFt!3lGBLNJ!z3_ZLg<;95zfj6tMUtWSpUIMz8R%Z}LWlCB1#%>Js5zJz#$9M?wDuBfA8Mp}bARsMp&05V&NDWxR3184v%=A("
    "0x|<tCNvgD-#juoZKGRwWl5YRw<|#mtMLZhGI3w;-"
    "{|SoKjOrp#$yAIaIeEGnja}^cGxEaHnNP^FQag%sz$NzK40z==%$QM6R15<;zm&eJ!4ME&9yZXml#Hsq75@eGU&NH!b)6T_MO&Rx"
    "c4M)LN!`Vtvx9-QBXAw%ZTKCEzNv85KXAN79r=@1J-"
    "D@!r6@Ob=c68JQpRKD??Mmy`uHqS^bvdZ@saVD6KGlg^(J_fo|<SBM4Q69^m80#?>ML~Dd5z~L(_AUw~2-z;HX|~U-"
    "J{mgn0CcD2K?+XA%qO1PXoTt|8o@eTqqLMvIGgIw9e;lSIY})H@ap197h-9dS_X#SgyMJ^W|rKhe)nhsd1Q3h)xruR}-Lp~DGr-"
    "{f|29gz-"
    ">91CJ1g3KsQQ5K7_D;)LlJ3X80mvd6KyIb`a@;yovK%iKkqu4{96N%2x;OPQE2UV~jYacCnK4j`jLm_YhY(N{W3@=0v(tF@5n6bq"
    "SxG})<=&%jNR5EVa+B1$2XLfk|?LtF=FcS@CQNmts1L+(=o*WuS5}Acs=vw$C=h*E2)}K6%FRssqqsOs1JKucAu$h)i*$n*&<4+|"
    "5Fdn9i_b=3>_wH4w>WzjGd=8D3<t9@~8Xp(tbk_f4IO|^Z`XWN=1=qcGUm$D~1^^&Bf61PG0UaZ>>$y~T-"
    "FA2Kz8~KDI6Z|8(3?$y>WI|6>o<b0V*hUReWRrezuO`-"
    "wRr<#7D=`PXL0cU8giB;e;a_lhiADf^9<I?Dt;K<zRe3;K<<6ls94Tj&u@pgf~0L2Cwu-#Oe-"
    ")RK(7I9vi<Oj(%nt&%xsfgGfNr+bUmP-IUc|Ah2;@_hK5kKNmY#|$=an}5W}!6=9c6~Ay4<}a(q3LpIB6buIB8*&qtJ-pCui?aJC"
    "WJL?>R!`%{J9YTPc<s^MD_C9`#zDA#^V!tA3_kucZN^A#}y+^DH9N5;Y=L?@-"
    "WETJgPYm#{CEPaU8GO<Y0@BeIIh&csZ3ONHEY?Qm^{K};Fc4(^>W~N%La939ROqP0K(-"
    "oQz_yd4TV2b9CMb6i}IQ8x62gE5(B`rzO(vfexsVj*qC3#U`(Y|jJSY(wcc?*sv;tuH7h~HlgeMlsAG%8t(;CxOaCaxTkWKL?%n>"
    "zq;F(yciQe>ro^V7CZUStVVEsVJ7w=X_Odc+7K@d2!SQMGxND_fPSmK(ptq0c9-beiV950MFFB-xV!#+>jO8qIm~b1nu$!W`OV<n"
    "Xyy+yx0|3&q=aUQ#~;Neg~jH<w8D;AqL6|LnkGC^n9;n&&LhE#L(>N0{LA;V=S4y5p-"
    "0ss8~`O9KQH000080000XP>*GoOxzLx05C)V02}}S07-6kZ);^OQekj#R&7acb97;BY*b})bS`jnF|{0NZ`;WAy8-"
    "`)0U<Qf#^l;bH`{vQVr5xAT3?W4r+{r3G&!<ZQzXknj@tEq?|XA`W=J`5l4`MuM9#cp-Z^jH<Yq7rV_NP<Nf;%M-"
    "QL~iM&{@Kyt}zU;B#~B$5H5)bWF>xGtFr+bGC?+<upo)(vM>r;_sa1Rf1ot>@oL4>L468zbJEnd)FBUH1YE&C3{4Iu}19s1wEPjk"
    "Mzt>qA4v(d%%chX%Uraz8s}#<1J2)qlAv=)P8m9Ki~{ReXx5w^0VxE4$m4CjGv=2n4SA`x@B=c@{>o}{j|NkMSlITz1_RJiIVcJb"
    "5sGDBkG6CNi?TvRgP(pCSd`Xc3_x<@{p$SUFRQ^0^W<{(2wFOr!b~d=9NNKFywMrKYsR?h5hb4oy_v|d2^$;xv{wcB5}t+dQhIFA"
    "tmlL&5I~a$SDw9l$#r!VV<XXKPchhWlpCwr%8Z#opG6F&gRC+JWKP^h1pe1N%!w*l(?6EIU}9R@i@q%tYpjPs1@_FV!q?_h<ljk0"
    "Yw_3De1Zi46>xtBmd>JTh9Ue&B=v_SnhUrk7#*V#WDWsu14>9x1Q(pfae!rssXP%qD2}nsF-Wf!BD}p*k6KtU^w7(ks)B`ls|K&e"
    "n>^x+~^kt&H1?FWk&Pseh|>2Fgb20Y|V7cL?E9Ftb<t;hbJYS6G1Ac$zw1ISkx#kX-"
    "=F6fa^y1(EC@BCJu2&G^p|dM65}ajH8$)WxO1uNf{*-"
    "C4X?__!*;IFCP9ygA&xCC_m>>Nl{0y%7C~Bv;b>FdpG9L7>3JPKur#m@9_6E(<Wz%WBin;o5VR!335Of2V^eS;Mp(8G_8`5!2iJJ"
    "yH3|!fZjWgjH-"
    "m3(`UBuYI#BHcE}XT@f?orMJ#he0%%kwg&ryxnl#rQNe&Z0LwA}ImFmMd5@Lk)hJ`04EFk%r{6XO50yO6^Pv`F6L3o<JbSE%YAVP"
    "2+V!NJ&UwUd4#R}pJa(#U8PZFk}7&w`JiHdTUEt)y^9j?g>M{{%Fb18#qfuPR;mit%|{qdy_dL&?gr$k2#%9YONpbs?cmoTm8^~3"
    "N0yifPTFAdTrGfL>fk1L<)peE?3AZ418G!8+`Iq^vj?%00-"
    "#{yp{j(Y?$K*aQ+0y`j4Nv5z$Fc5S*#|1qZU;KDx6a&lz+|PcVpx!e^OzKk*9Qm|OLSP-"
    ")@W?orQRW(v83vv_P+$&*mj(IjwhKe`)rg~cRB9}6i>adu(4zlDWo5K$kMx;c)VAw0{+77xy*~X_Z_tn&^JDHc;jsiXsfP5<(lf!"
    "r=Ek&2ICN<yT9B3CdA6Wp=)ecZf+15xBNnNo3(<o#E=EqvDo=?1SlM<U0gdS#U}4}8Ae%_Ul+u61(EEG$PvjBQ%N;bL4~!tL8v~E"
    "vW^*5N7&><sKY@>R3-FnH?qU~2ouIHZvQPWt$?%^ilflKokhlpY+ii|-kXE4AY!#DgPII77={}NXc`sBXA0*L5x=EC9`VGLHl73-"
    "64c>U;>VYqES0~-^PHFO3&U)Ic4DBMsc?meb`UNv9xrn>FlYA*G2+?ej8{qs-OokW_Ypg)IaoLcFK`DNuG=bRq#f!nS79u1I`Vyh"
    "pfvC%w4`6H|*AWCPv&yn~NpyW|DlG;Q^tpo>4W2T{E=p5pYa*5QYPp}8876*K%+itv5`3lf8l7FY<CnlnhO*lEji_HP_>PbD@AvO"
    "bwaJ(E64s=G;Y*X}#;%h<41z320J$9mqKm3@&kgC<BGRNo0w2ABMFvxP#RUB~`H0rah4*3(9hW|&8siwUR-jR&zdPG)3c#e(333{"
    "Or;7YoOU76tJ*eNbq+}h~Zp<?=2ZI31LgzkM@)AC0XJP0bAJ6AS;o#tEI*q=d(>SW45R@I10l#&7-"
    "Xt9hGdg#AnpHt={|ThpS<HoVc5<N1jr|8#?Ot3?g)87ACfN9hWI{_|MPdW#OhE)d97>BSE?19cuM6TxBpOzQZZU7pmn1lgISvUh&"
    "pe2Vrxl|@cy%kN@)nRpuu0O|UIDMh-~<qRH1&fPb~HAfM-"
    ";3p#}?jyBHVbOW%5KA|C~T%A_q|pX(#w;vAGaAa(A4?k;t0hPnIXt4EDB&N%)q5UAF?Y{HPOY4sM2qcfSk0XG$zG2C27uq?v(ex|"
    "2G>;~qvyRLsoDhUZl~U+n_}<YPraSrvqsgB)0TOjktUxISZ=X$?~P#fOY&37!>vwmxL)$AuVyE>oq;^$0zg<pY)f9Y97El}*M@WC"
    "dW=fQARR2k3EMqos)=AJ6;`zkF&AfPHOF|6N58<7v?b;h6d{sDiy_8j;H77TSQ{yF$FoGxeqZw#;X~m#jd*U0wlOM`T|;29bfYgM"
    "|q-"
    ";b`HYR%&=J_d{wm_aOvAU~#S7#?EzIQ2wkcYr`^4MPTAa;n~98(?)yz*@_8Lw#E!IFB4O2VHz{6momDt1Q}JtTyz$olwo0nsw+=M"
    "0+sW`HQcYkwB@pHgPm2(7(~6|E9DTUW!euFszHl;6qU$NgKu+5P#QY>d#fhANI4+Aup^a~i#o&zr`)owCGJ5q<wYk}X|Pff22tfW"
    "BIpY6BFMQ%G{H0)<?(^IXLJr6Ghbb0`%5(VF4o~b{rQe#<^#_5$xmeGY#&lsptwP=wt><&Q#N^~iDIEnIBK>hyUbIp2Z7<c!YL~b"
    "U>5)}s>=(6jI2Rcv4=e!0;jb({a^{3k0{`;hY4<=L&Jab>4#B1e}<KB0^oDTSTUmes4^D`OU%U23FLHGAt7f`kf%jDEk8#|m_8Re"
    "^ncJLa9A=GYhnP&ou+{w>!XA(WVm6%<nqj(r^C0U-"
    "ml6OGPx+woUzF}tgCv(@&&*gRxIPaNN^{hKrsCfx$t>f&QSOCw`nF5<r&yf`kY7==b3DSxQ1fX-"
    "u$y4@$~gFeMZMc<Cq&}i&oURt)2n9R^51IMY*;aYe!?Pq_Hn>FlK=oxj6!KEC;T|z4v>~u`&QJ(kJR-"
    "1i<|uC=zF0t%A!dwfk`zJn5cy{S?m`=r#GqdW-"
    "$TAkCHnAS7W8DukIUpUvGV_aX<dVo}1~h=J_39{<3`JKuy$g|4rm6GtXk&vdjnCOx<jxz?gV&RmmSHQeC##i-"
    "DjLDe|tF(YgJ3M}E9)r5ii+Bt<WIP-"
    "%iRxigS&4GC5!T)&lbh#{NY2t~$K6*Pl_!M3qR}WqgM^4X#RM%ewNLGW9;2YHq{5*p*p(T-"
    "gyKWS!8SsmK@zM6(g4N>S3+%L*Lj)s(I0g(Zq7t;<^@D(BrCX#Gn1Sm*=9JDU8lrk7fNJlW)T~pQ(m$g3BAA%^5xQ3_UnmwJ9L}%"
    "=SdsuwlnmgW(}Zf(0<51Mnk;rjigYtf7Ezui$O=FB(H>lb!r?k~9UP5PI|IRB^3)^miSwI7-Zyc-"
    "5#m)rb6W#$vLdJohzuz^^HAGC{d2@OHhV-"
    "C72So%5dT<lV$y2@;X28IWc+&#=fmIrwDT5VM|?NKDVn{VAWcfzR~Z(}4b`4*=a#!rbv9xAEOaSfs4JmeZewe&&TW<J+FCI}<ln1"
    "apQev>et{oVnqz$ZAScCn;PF`_Sww6}qWCFD>aFYNWYOOCb!b4N{^jNU$@zHFKRvx44KFY5uSTaR7>ks(rjCY(h;Qyk$yae*4@cv"
    "Zi*tplu?=dUc7Abx+P^v<93!F~8%vx%Ha1OG0$?nmjqM90vL#w}t!R5IqHI-"
    "8|DuIjTOnvZ;l*`4k3Ixn2u=hOuYMfki|*>sy+v+tgf~pUOQH(y?p{p}|6)6r8Z0|{l5pF2*s`eFB3;a%gdH<vh(RLkvi(S}XJKr"
    "qC*ucP4yLCCrl%ethm<je?0FjDc5}#xL4{1?C|HvHW#$+BESk12_fO1SwMUo<rJC~*35k?>b4mw8%>X0Ko*8Q_hef84&%|*ncO%#"
    "+!DgOiN)P}*X07(}>RH)0K}A#gp-"
    "`p0{ZOE_HNF9?701^JlS56CQmV~Sr^5Q#F@2j>=&=cQZTVw`(fkz8>pF(ltsQQ|QLwZ~+N+|gJv9<35%V}inV`&#>~yFJw&y|2HQ"
    "opodwRO0aV5{l+C%E<?Ld2sb+x?z^;Ey^4yrc|@`)>!ur6A;k{b|Gb4RAp^Nk6AefVb-"
    "&oGu;jfbPl(Z%7(>5w>{8hBge!7ZN0+^a{HUmt6&8RG0f16^ZuAnT63Ic{g%Yd@}lZDujoXJ9G&_m`s~P;fmwxF26!oqj704_Nss"
    "g5mk~o*kXm#sKL$Yzl4{^ZVF;xQ8SS^4kRs@7Z%NTYeRL|7dtVf%Tu{M&9vaspMM~ud$`pG_O%o)l^TtdtLWh_Nct~@Vl(#`-"
    "x^mw3Dosva{gbguHn4%@!mw(cza2oG}eAx#$^Ky$N95P4)k8m-"
    "d}Iv`)_Z`_^+1I!An8Z58HOD<OChqafezhs1nmrN8N9azn=(!ng?K&ThRxTQ>;td5zfg8j_FeVtIKB!jKi{)MnLM_|uC){}f!wL4"
    "VRG4rGvzpohgRA1?m-xU+N1p<||L`8Fg#>w(j;wbm@m1z-"
    "t|F=?G`Z41*f=nFovs{{wAI+y1d`(i#%7zlGeQqEC9ZqED!JT5A<Cu_{WyAak%GEMJR$<-"
    "S(Ez=VoiiPeKqw6+CjZ3o}$0LAwTp`z>-CZ=1X;8Xdz1#8Y!F1$5_q<6S&AUDBm|qF2yuGL?^0jcv;JPM49%ff!tTpnRBW-VmP`;"
    "KpYv<<pscTFF<%4p%a9Ix)IUe>8B)cY<BMk=mo>G;t2m_F=|KC=#Ix<h+xe@6u4U1T>wladvu3hU=X2g$+?Y+z(jt28kBc@&a%|H"
    "|5iP!Bzl-w%S@B&o)2K@Rk=zHN~vB83`MbOviZ&-^7<$z|`BAWyeYno^ZIv`HOE(efl>=#d4{IB~U&5JF9^+CW2-"
    "@+8^bnzR>@+c|0@6xAtJ!ge(U>ABrH8A93ouKZkQ0CR9nSAdk2C66K$bHGV+Gwh^XePPV7IS4wfy&^lPKL1VmZ)<(qg{ge-"
    "o`t&8*MaLwDpuKOeEklu>-sTucvkJ&RIiW-"
    "9Um98kpW$y{L7V)M0a5aq$ee<(;PItwS_bZS9slJt5DSVSz;xn2&l&03u~v1pMs1g-"
    "jiVp~twUPWt4uArqc0l;f8~sCR&;pklwj&YCEVZNqZK^@YG%GbW@m6A>l17?WEBonASkga-%01Ia4nZFTuZk4szSzR~3-"
    "Kk7(BXY5F7tZ8!AsJ6sQoktkpW=(5TRy5;1S>L}0s@=jC=@^!;?<0yb<X3;J5{dG&d;r_MnbT<AEH4|=V1PX><E<euk2e&ERuR1*"
    "s(CZh0XdrQU&1EzbDBRz$)ncoW4bqYM0r9CsFKjnL*5;vSZ=)M&1#Z02o^;#ndOzH$;}#aC!~HT+Ll^cBKu(|dK9`lAGR$AAEs@I"
    "eQVF~hvv8y1#LzYD1DYD>{5=<qR;eU#3K`NukwgEv$D)~fBt#r!>`^p{I|3F>-"
    "MiZKXc`S#RXH|_lqdN9(dLyQg>XCU)r%U|06Mbyl0bF7a?5Wy}(uE;zyMJ)~TjiizTt_kv8P7Pv1|&rTD5(7b*7ZbA{@jgd#MvU*"
    "1Ve7A-"
    "$7?XOxMtIqS5cYK#6&>i~)R$K8(!t3YS$~0KXR+evN<yL~LE4OQ$XOrg{o`baBMZy~q(lYFW7@HvB@F4c^rX3j|xHveaQG$0yNx{"
    "v*C?Bsn|IjwKYb_R5erkVo66!KlcRE+B$BLAx861Q+)}9+a%S@z>Wh4+WL2oyFOQVy(M#H*k{wwWH?K6y;=i9?lXUdY<_UoQz82O"
    "183*S&I;=mh%1u8MmC_pa3ELx}@N;X=R4UD#+7IND9^cyN+-sM4>-"
    "ndfQZe<PhFRL1&@OI^jmZ){O(i^0VYYfet%If~!Ya9P!?+!#SKPVZVrP2^DCYkqanj?7zYUwPG)+;i(GvFJ0b_jFM_u$yDaR}{Ay"
    "s3u*n&4@Y`>ZAkL%B@qr!6_QYJO$cz{E{N+XmOWe~6!TuR5)2W5mVL40YxGrq#`j76je9nt=!}D%lQ~t%*=HgD-LTdO2>Y<JS#a-"
    "gJDzJO~7%-"
    "~4A=s;;FcY*Q*UMcmJ`{!xM6Y8moCfw<Z@5I5ql8*RIgLyDGm+1oAy0hU=zM6KHr?M8}GnXCb5HDQ6GjY4kv>LxtzAXWYLZ&+?Ym"
    "w9hz-P=C=7BQ|C-tLAVnn1oSY8>){QL`MQ--r_E+0Fi*ydjeEynU~c9g3-"
    "H2)`a|>jmz7g|E?tE&jO(`zA1!NeM{0KJUg0^I{Xci^-Dif22F<@%xqk15ir?1QY-"
    "O00;m803lGez8sZQ3IG7fBLDy#0000<Zgy{LWi3)+aBx;_OkrYBX>et1X>MgMaC0%;T5WIJ$PxZ-!2e-"
    "E2#wT=#QEAB4gmthk?lkWztwV_4~}81$(6JT$>l9cJ8I(p-"
    "kE(NcS%WcleULeA1>x{c6MH$nOWZTBui3Oz2<qs^Tlv<v%6DJNweYZ4uRkGIX<w8$>9mj6IuzmA}`6Hk~KqGMRP?{4zJjZRl}fUR"
    "b2#Q5+vdwPX$eGc`5MuuI6cSdq+!#PZcXG{C8fbDgGO$jOMVhVOmxa1iBgQ#}ya(xU+gp?=FO>K$PI%#fJ-"
    "86jvFn1zoxeR)~_L)JWcaJBwLPB^Q(O9y!e=E0^O!GM<+eO;eVPC6jeNu8W1F32V4pg)eBnV8gvJ`RgywM>p3zuWklsX~N{?lI90"
    "=RRY(&zx8CQ^J&r(r2>BEv|9Ew6$@|qfmiYJW^kCYd)Sfe?u>SKc6Y$^;S6@f)rm+L39pze!EEH1qM>(p28U7#scm^K*_=t1#|)L"
    "8RiX%Xccxh(WEH~hI%Q<|o8Wnf=aRwsY!*viRLb5#W9q0Vv%O$M!XqJLhBELu8HPC!b*w%jU$pR@bvXTcdKTd+H!ohiVbu}D0zM5"
    "lA0I^@q9_=F&X3-KXj11Kd_?8G{PY-p*?SB~2&8aAcmVcLB4-r1t>AZZk|g2Vw^>$}!Dvjb-_$$-aZcF-"
    "{xuv$mtv+|F$_+FQ8cUXv}cAtjmfWCjse8T0hcT`+2KfU<20ZPmRBJVmLIfuU~@PloK`F&>c5w(f{~Vuwkt7wyc52Xv$_gT!CI~j"
    "ng{|rI8VMj9-p8@qUd8O@_=~uG(o30nZLL3DR{wBp0g+w3&m*woFzo(zH%}e{gP)4%=)g1PsIb8jQw6iWU|EOAm+-"
    "ep_`J?tVlT^${3>TD|x?!m<`YFKEk0W)-8D)X^{;?kdWuV!ABN|Pk=45=D27g>bxQ$`<?vML{7Do;(-"
    "JpHo#F?5s@=;bwVs2NK%^ZgqH+)f(?==&`|&s;-RaM1{IXY#T9&3(1L$hbOCh+JikY5=@?~=vDO&`eFrw^3({Ds%ibDcQT2`RE-"
    "&i>L4hUfZBV`-gFZ_VeuOX~&&K50$XI4~XI|&pNAD%CSa@#YMFpun)-"
    "5|dXspX|`v!2NtkcR}IiftRCDSVk5!JE^a122q0hL*D^Xf~xNuz}Qy)>}VzBggjzSj#affmdm&<icWxfC%gOLGbkoKFwD?K(#wDb"
    "(90X&lTE7#4QNy8^3DyQ803n|8LyYjyRYxFxiJ)#zjv9I+cu8;X8(I_wO1wCwbPD;fII^@3Vx2~_2B-"
    "Q@ZD(RdmF6k?Ss{0&<4i>eH(n-"
    "dIQ$wcJ$Ojeg7{H;XTIA8@xxc3}hVHt(j6~m;^NY^qB5A#@HmqgxO9{sABo``#9FuX^807l_CRYBz7u`QT>Vq5}oxSwP^=MeYUXE"
    "oJ~Cm;^5P_ye9i)%=sRdfzcj(I`T=smP<;sJt8Q|VGVsU=kSYG^`WP*`$cf@R0R#%6ZS!mv5t@RHEr$=qQXP0MM1AyPKnBHnB0{w"
    "hrd5_*b`y0-XxEf6Gh^6bk+ouNNGm}tNOS~2KEJ;|O0&&XeheiK2Qr!;0mSOi4+5Ih^fJ9y}xiOqpA+O!mn?K7J5Ik@JCr-"
    "&npY6*R;<MQFUav#%p$v$A`iyacE4!9ZoIf4aKZbPRbBQxNhSLq5vkLNW6sgrKlmKk>)Lrqc$iaC!MfH4M1r-"
    "IVm!%`r(yWo5YwQNtnS9QQutHFIwVXLf325(1%joK-U1th$n4{b&rNs+0XYWd-"
    "5DzvqIESJc37dDuhV;{Y=wy$&5>umJcYZxki*kwF}9<6l!g|kYimaWq+FuvieKh%4=MeDfGGgX6%|3+^%C$IG<df;lAd>(yUl&@q"
    "TI_?ve-GPn6Q%H5l^a2iCDIrb_oyJP{wMys>visp;NleHLQo0hgH3CjB;Phj?7Fz$eg>JAEntOS{XtGi**ej<oG3=tZK&D`Q+<*5"
    "5E8+w?4unpcuAw-m@h2wNyf`c4gl7xW%Jdt(o)d0Is=*tWezer1Ax37?v#2)LjOHYS+A{QBs8-o@%D(bmgXm5O{loNjzZZYv%-"
    "^=2P&XYk+Am9Ryz<yvn2zMtevBo-Km>^?jKUsztu+DORWzvbXeZT88aU?lt5hST+HL1=4?Wj)x1s40gE_P<(D_3`>;45g?EML0&F"
    "K$Rj})qvB6kp*)sm4yS3#UNP%vhWje_=6_L(>MV6ttiAP<xSPAzWdLf+Oiw(Su$g;viTE&BkH5K?ds(g$OA`S3HKp}J5IDUVm^(b"
    "ubj!W`|99jT3ExW1~xd_NHxBy6Heg11x0672Oaf%Hq0u3I=83ZJLn_iowUxx?_7I78|d4i1&S-"
    "Mb<}vkf{cp1|s|V2hmU>cbb$_L|#-"
    "Yi<jCtLpZAn^n!#fFBAbEQ4kMTa(QL8_O^C=wo@40;W}2E?JsJ?6bbSy2I&gABM^I5Ug0W%kpw5YZ6*Pjv+504cnmAV`o6zsYhjo"
    "JvKUor-?||M)>&G(sytR9AlUrATpy9H~{*DjY+BN5Fkljs@p6x`yo8dX<9NYQX>8Yvm2usuIi4*v7mb2zldqtm&mz<i9ZF-riLlr"
    "wqZ6x1AbPpeAuvr5X6Nu2^9;J#*jqxSN6b%Q;{=kSM9pXMiV>u*hw$kFMw6zT~aAg)+*m(^H$@_I?n;Jf@ZLndTMM8g^T)Xv?*;K"
    "GTYkcEctx?wB^oonsY4T{2wfIuRqo8XSaR8mZhmE?O~6ODBi{R_eo^?7(4sHSg}zateHi1cn{r^66%-(E|qM(Y)--"
    "MNe1HDKC&5<e3G_30NPQPfy3m#rdvlpB?6=-"
    "4(1DA8SG#?gkD8lqfC2OvhJS5{y+h91@cm<ANltm4%uu;e}4XpCDTt^RZ*RYRYzUcHX=v*`q-pc&jwG5GQ222PoQb0Y7Ekjc-"
    "5S;K8RGG*9#vEs&ARR4IrdOjm%}_sUT{<n#QmhqW1v9^bSS<tQ4e;TLRrJHkf3Nb5j(2pX$^6UVO6Yj?Lf+tt9`vITAacHoBiW!p"
    "4SnzR@a1{<vdXhV7SXuB~kk{e3txf!*>cpyq$o>U`wFxe~0My|A@xouGQg__8K|w@e)CAml%S)V*@$sPO*-"
    "gFl>+YIf}3IxBCv%jZ;<Y^Wprf~ij+7c7Q8A36hbe?3}nm~UY&{+@=r_<JJu8q#m$ud!oyNrkaRtfyiy{(cO7HwLY;<Ws!ckBLm"
    "--2XB<Dm4r&{;}|<Bx!JX?Kdd<YYc$V(o?-puMLiWy|g~-6HSZ}6p^vW#(tu`czr@Y4yjzEtWxuk`G8{-"
    "g;B>JtOj#4FKw`ZnVgI&TW2abJ^lofht8?nXlADgv-"
    "<Qakp3_?cRwoWz52t`;8w5Mf$k9+i=3wE%DWEg4L2UT;s0adj!fOWeRMdr6PtfA-"
    ">ydoyoB^&_T!EoFaHTpO9KQH000080000XQ0|xYeFy^p0E!0y02=@R07-6kZ);^OQekj#R&7*eb97B%baH8UE^u=(l~i4C+AtJ-"
    "N8&$RMQ8)9iPk+<s#MypD_v<3Vf2CV;3gMv7u%`rtV3J>`>yi^1hlDn0pE|~<9m)hyAW}L_MFR@%VoDWZ?{sWndr7#K;LZ25*{;)"
    "A=<9D&}dfP5qPOaE{$bLg0Wj`)R}aDvUI6gjGn{E`;FCvJDbltVT6)tuHY2T-"
    "UM~D12ylQGlK)cmN;aRFVNU#!5C9zxK(;RR%$Qn+7m8ujEiRKmOZ)-V(49-d>^wkoeGM1Ro$af$-"
    "MIwk>dCAit!}VNYx#yGi<kd?N+-"
    "*gYrYdi|kOv2>ukc;Yz|S4bj+ktMgfFrTdYk;7H>FHOk0=c%fCP*KQ3&s<ic~J4+C{H;PMt#Ow+>qcDs#Pi@Z8tLX))5yxH+{41p"
    "+bR75sy7jz+3zbO=K0d?89{etjVpm$dfY-N>ATt(}M3@etQbL2N)Zzv-"
    "K4)BG91y!#hu@(pZ80X+vr9VHgbSRXoP4v<oqC}(X`3b1<Vw>}7D^+FR>Vm%fwT$K<Z414rk9yOS#*^__tm!9`Do@2Yg1N9w^vps"
    "HkD2J>dHo9({ZOJ`MCD53)$V`wfM;gzvoXn<ktCuy}X0k4{k&5I=X?kn{;4}NRwRY{sXkiOhu?#mH@S`A5P)jKb$#`Kh+QP3xf^{"
    "OHJrVWK`$VvwF|UP6=D9%rXB$m&dh{XtzbouY}zQ>D(t$$Fa0wFi~NCgS+0EzTq&A{p)KXjPZJ|JQITHwKJ>IG2OR#UKuPb0Q#1!"
    "3x^Sv!*I1%TynFjiVr#eP#5iBGqdrG6XC2|Px22utca0+|M-"
    "NFt*U*xjb6%(p(nA|xW9D*UI7z>F0vrU=8<C0QC_gw^Z)x1c4NQt%sKE|koK7uNaM1tzB?sOZh=ao+)SsiWvs#(LDlUQ+WUghoPP"
    "yRMoD^;9yGUw-EJrV{y?UgEqT@Imw?+l`Inf|&+(@XgYxYxSHYoEHJ;FW$|((k-"
    "Z&WdN29~fsDVPG0767~zfI$P`K<m0P)h>@6aWAK2mk;8AyD|_-bOPF007-"
    "2000#L002&9cP&z3aBxClb7e_wVP|D7aC0%O8f$agHuAe>^dB&+rlRglj_umM#y6R%A}O{SzebXk&Nx0DO~MjmzK#H;_)`D(+XX-"
    "pA}J?rj~|=}*cTT2ChrEJ7f}Ark32tGn!WpWD{)dMG}|o#&)p6Fpq!@Wr4xA$kJD%JmUMWU(cb+X<0)X>cg8HfarkOaA!*Cgm2-"
    "G}Qr)<49wu?jfs!#i{WNisWFEqrQ6msKOL_$YAmj#Qj5o|WIIw605+$k6s72RKU>zQ>4r|CCCHxi*wMGsO$f%$}MnEHTxF1I~BGZ"
    "k}-Bpf0q>oM(a3WU=;JFj{pc^`Iq9rvC_sGEsD94ZZeP@tlgE))us7KA<NBeJ1_Q>JU@jnWrOB#ZnFW&*u&j)V~oAHkK;Q_>x!-"
    "J!v9CPTir>Xy6DsWGZkAEsvFGRlYypL0twp+b+tKFJXZcX8!F29UDN~}3e87P5V029XBt<ES-"
    "<FxOhW^PjYNK+cQLJ?CQCq}z94wE?L7GP%qCFZZOA6aM!q;oT!x~ZRVam_|?!*;^L1EWVQB}Ti|XN&>~ggAdrXgcq^E@cdu2hMYx"
    "q2kV{+z0#%xn|`Clv@&jyD9a+E_^4@P|h+q$e`S5LQE-(gEjTQS^?9X$e-"
    "#Q%CdVl{%yDXM`BtL;up5vBVVP8%Oxa(61?{VdhW0lQN(mkRzFzAsn1s-"
    "nV$ENj*X!0){Eq#QA38I1Gh(vf8Fg{Zyf8fZ@s_&dUEvAF$(s4mBt%llxShbIC-"
    "GNAty(cy8=gc!Qzpdh1+QJ)HVu+;#lSk^rfVg`iFzNPc-dS`N(DBGZOlYfv*sUlWxbXpml9B$s#h2eAGW!rls4$!FTY#X0GRl%bE"
    "bOT({{Lx?74I`HzZ$w>Q6(ZcZ%W{(2~|G{+!QxaEik&x06jEP}XLl~mZZH7C*qLA;Vumv}K{1bNagKI2Lduu2a+S%fZS&BNliCH|"
    ">d6ySsyX{dJ&ehOI9P76AApL54uQBT>I23(r3&h-"
    ")jzReeno3Ys{&4lP25=2gI9S4~RoEqKV#cAeZM}hef<4zFde9I_eDhl>6_1E-*a<t#S6XO)D-"
    "e7SCA%uNW*!IQ`4N0)knsg@R4gDYaQ|2lDFMmo5Wh}E5CFALJX%{Y-mE%XG;k+bHYs(;py)8$_7txPn;=Y?wH-"
    "o72Y~MhBbN$2#>^x5@sQc4XxS>IoLa^s%Ptizna3FF;H`evTXX-"
    "*C+)1ujFbn>@QZFSvd(6hsBo3(gifr#PKj0D!#Or&ZAAz%^SdLWg(pfux;5-CWXqbVtzX)g6i-9dm-nx*IkPxy~LEv@5RaCjy1;m"
    "yxLZAp%Q4Di868OXv)2P%bB*)KSfyC(Uk*={#P1#6Z#rWbh-"
    "I|<TvT>yGJc18<1gLRoRyOJ9Qb=re3iv|CuB|b9DJ<xPJo*tRsPO8Y!2=(N7UB1Wjgo-"
    "~cMz<Tj1T=3G$3nCt(Z{3TwQ5d70O7ac~^x>8Q0u6OrXpK&dSM4B)w{>N?|-"
    "WP+|&2*`FDdhrNnx%W{fXP#ag7G&%P>AXnU)c3n=8QpbCiIe^*Z7QkeQM0iY6`T+J1*T^fLjfOo~!Pc15knA`ERv{R-{${UN-WOs"
    "`(9762av1r&lpW+4LE^|={wwJ$z-"
    "cES@O2c3Zs5@gfS?j;0>vwoPg10UnLJEYxcv6T`NkdwsI$!Xz{erR;Q!2?J&UKJ7B`J6RDTEDbqPOTH<hUbQWu!h2kmu0tVDpmik"
    "67##X?{}!hk2wgMVj`&WWyHX#$c^Rk}S=a{QfKXWY8Vf&k=jBDSGvU6R`IjDE(!r5s2;k!ODigZvZ$ROxm6?ZR80<5QJ{o#P`d2{"
    "ThG-$AWx#O&lLwO4LXlDUYN-"
    "=*2o`itAKgLo+j1(5Errr5+OngrP78d`++X&j2GO{57bje=NPzqBU6&M623gENnq>m+zQ<(9I|EgHQ!mcz=uQ_8b6(voHVpHV<VA"
    "P@E_shI`ZOL3)n@sF+quw?tL-~^kVoqGzbyVNumi}7XuY_z!QUyc?FV~?0W5>4b<eD5_-"
    "IJ+H9XN%kEXtIlnrW=Sa>Fb1U`qSyh>&dW*(AEX@da{qqkE^a-GjB`iC|`oO6S*-"
    "C8_4bK{m<>z9Z<gC)|ifr`r7gwOcsGRiq?J_M|c~U<G-"
    "T*AHYaI(C1&{2MkJ)^fOulUa3_4iyCeiH~qnf(PVLPeU`WK+7hT>c3xc{^atmo#c({SZrohlo{g_6IB<aS$A`&c-"
    "k&TS%@r3(6NH;&thR^+^nyX-vIrk)n@j9+ftb9J9ore)IVSqrw$I`P^abt{%fiOZMkzxvqiB*w#(0oeMX(xx?1L7K!l1J>GhBxfL"
    "(DE7V@Q}TR_M5f1y1dv%jCapE_VXu9&?ShDyv>?VeX_pmPwMs9>|f#IG8YcDrxDB4)8uLEe8iA2S($TFc7rPB3jnL3L9$-"
    "qyy~X@-"
    "W)KL^DL>v(=5?1Q`TjrX$JxVRX!C68Nejg1@Qo!%7qV&jMwO?=Hhe_N6B`V4$H3=J}AUiL7q;0=OJ;HGyxtg3z=ct#)GM-"
    "hmhmfwBQlcN-LpiK)wJN1NP0?Q#*r`Nz>3tqI$yUX#$dlOgk3iM$0_c%4v1J|}FVS@lAsU8}xoSek1hLOG~tfGu2A41`sY(*UO&7"
    "bQ+1eOt05E0URk&V)!mR;(4g+UKNFo@hPDMSnUQ{WhKru7@M&%qZChm#>beki;W&JQTX(yh5!pTC2h8Uu34pU_Gs~lvI8oPy(emR"
    "U)nf{h0GaNf1X%z~d`NHfY27kR(v%BpgbR5X_d5IH8eE#*rw!0VXHLkcf*@+ebhk4q+4v8aP8D;}l^rGz>Ty%bSah<8w^An-"
    "!JpK$J9#m?{Cb)29>`|8L0(@LdqQPkKvJt)DJML6IL<Pz2v~p%+M>haf=UM`#0gLlAQ2huFy9a`!6U*nQ8tgr<X2X8xqL;2j2$<Q"
    "DueDARedM@22-"
    "slmMBZWm=t7pfMc+ch+D8)%d$G3)$^74QaGYpuK%@b#y&4%LY6W9X|M>ECrQe8eD;fsH``PeI$CAlvW^=aIr{KCKUpov4EVLKwMZ"
    ";7tRt5YSdSeP-"
    "B{?7~oepP`CY<o&j*E3Uhn+g5ML<D?EIyaJ9cTi<nPk0MN$9vBW7p+)~g4r>}LRQ5!lA7V$wXFvtzO(;5?XBy&!AJo3l(;Lz1Go="
    "A2JMT;3yeZ@4pc!6>o3q_1m=F#kFuvn?TZ(C8%Qpp&Lx*GLZd`os9-"
    "cY9yT3R0zZ^i_u>a+aK3A$fuWSjCr7&RF*pbLW8g;ub^)6=+g`d27E^#*9rJ6kvTAeuZn0a*kifAv*TMf&Vr56Z(I0J8x^9M4MF$"
    "oV=7>E~_!*P-c$yKz4ERC<JFp`CKg^M1A3RRY87rJW-"
    "1WWoYZ9V|kry4i?r;MD_fYO9mmwpiVOsbR|?C;knY{crP%M2a#0*}~~Id>*VITo_w$fD@4Z{2`8QI`D0G*-"
    "^M6a$saz~69eRaCBBnckWQgk>_>QX|F^nN{$Qo^oCtN0kKBbg7wyn#6pYQa%~4jvBNq^XeF@Hl+Cuo`0le!Kc!lOkeFzntPn>u0<"
    "VOP2Av;v65D)>rYP+Re09s*W`jmOY9<skZP#-te}9}5wOc~YA)7}w~fVwl|W&-"
    "!Z*QC?Rc3hUi^{y`S3T?Yqu(WSG`s%$XDi<_%%bjby?oG)ImAX!n43t%G&PLfw9C9qb&U`cPDfr{}G5_+yz^s&|=*GqRuGZZuB_>"
    "q3u}H7^2H@Xq;c_gg!!=SizOVA>6)4JxOd=h#xx7%skoeHPI?Rg}CrTpChP}<&6qn<!g(owEAEkS8A_MO33P#QUqMj9L=jvy12Rb"
    ";GrdkdOcr7Xl$g)H{*4|wT|sJNwzvRiClg|u+6V*u`8b%D75_Zk2=qMO9B?3eAEH+EeWW7;ZX%Fx0Jh;FRZJe)yD2TX8fH9_Ek_h"
    "ne)Rjz9+-"
    "4Kj7+qI$T_Xk{oO&WD(l41@=`IKG0P9T5j?65%o9Uvb0+tQ=iLs^uNLavBnW#sJK!3lA@<`(ipc}{{v7<0|XQR000O8001FSCyz~"
    "NV+H^K9T@-sAOHXWaA9L>WpXb;b#!laZeetEWo~3Hcx`MhbY*RDY+-a|-"
    "C1pK+DH)oe$xGi6*}FAlN=|_HL6m_6(LTF3JJobs3)XoF$1h(@4D-"
    "C2>tapYa3V_Ltd_G)%)h1XLfdG=XJsP@EC>U0c64iKWiKv95x8>Kuj2)oi$Q5wca&8xWE7Aq?{@Rd_s_)CkRP?ngnx*XktYykRlO"
    "NWd$NSU2!&W8zD{tN};fX#5BQu3&tm6k@UPAMh4sy3l3ZnP9r#Lbl1{`Ij_~`3M5KJ6=`U-"
    "gai$t2og&XK#~aAl);=S2vjOj1dS#qe<PZXLl%63<v`p6T6cUjo*ut@dqOA2Cx657+Xe|KpQUt$TR5aj(y+0*3qKICCgazm-"
    "^i^#T?EltW3E(uYTJeJ2W#UG&=7mrZMOuUvYGwn@bHc8E2>~+Dcb6TO5@vhr#N;EAY@R1TerSr*YG*^E(uPX$EoUwfQD-UCTXL>G"
    "Eoqf8B4S^=kqkWO+c2V8I;1s_S(nKcY0>%ujk<lmfYufDzk_+eXK!(N1W0?W%))YlZL@iu(U7SL&q+@O6ZV<;gH3kF;~eH9J@p+F"
    "}Eb3Zapd$)2AgRbQ|BVShnLvPC&Xxj-"
    "7vO;XeBY?$IGCpM7oNgJle^ciDFA?5m=WT~X+J>HFpheNXnP+x7cDN?q?!*UiGO#bSp|$2)DxRP9L?QMr7D;#+7rY@9B(hUs#5P*"
    "w0}SbZsEM3sBl92}#kiq#fZhmIk1^Frm=`Rc{-"
    "xmFAF3c1W>^^Pibd^a<%2bca+Ru(02r<omWsc2pc8S<|e2fk_f@#`;Q3pK+buV6;&+Fcr*c7!Fm%@ajK(_ZJs&yez=1>dC<(Ux04"
    "(F>~RGyH)~!?oMp=9On(H@lu=Yr+=SXBwv9-rZ%4cbf6;&ardq)=d?MSFUK6x+^;dqAF=`4|u-"
    "!)<;)P$hwF>7mM4rd&4~`h0NPXK{H)gbpXn&b5%A4RBU&eK>)Gx(vTJ<%^(<TmuVPY;}GEXo4p?S+$9+Gm?0~w84YqqIs2B!PKmp"
    "OY;>(?Rh>f|do`Taj;cuv0iz+dh8N7L7Z8VH86nHBH@oyx?k{;Tmx7D5l*(nKC8CJpQ{ah729iLsICIG-fS9N`5D95Q$03k0O@K`"
    "FJe1;n267oIm|(ygn@ZC5ly=MqHFqV<4&V_8Dnc3`KXtkz|BFBHx}#PqCAtF*S5kyHR*s6#(K*x8@jb`}u^&iJ!UOVMzyk}w%T>~"
    ")-BzUUUEN&_Z~7O+o{%GAPj%AanOj-ahp`Y?<WW+QQw7D$soKjlqPErzubZLg5QaZ`lHOQ?rr`qwWR}N&;bdX1H&F*OhFx94WOsh"
    "=;Hi_b;20jeHfP{^*MLRv58j~bQH^tg3Be~+PKZWucv|7FDj!0OA)i<N(^L0nIPQP<mi!rc@V%;XGgYD^X62Wp$8{B5zZHs=!I14"
    "}i4?C1i>9$Me{x84tVMdhxw`fI!QHLz^;a{_8Z<WaFt8UwmR}|787Y_1Yx=$}mGyIy(+er%19()0>YKG$BDW60;bH3<oJ%GXRhX6"
    ")(NfQPal_izV$8mj-!{SE>UYUhNYbOaiR@`!#rYkEwImh`j20b`S-"
    "Y~XMNf(;LxGm}2tlfM_XNh^lAJGfB_Y;I{Xf5^LcPZ@wyr_<GY*+8>-|W@OS^Aj{LF-0Vn<^S_>F?~jMvPViI1#Yg-"
    "hK88BgIo$?dUvejg&CD;Tl-dlnbc3hAvm1oy<khf9E4v<_`db7JW}NQQow^3zeM6Ll^UHS$5~E;?$4A&!)r22ZRkB*-"
    "7y`7aQYs`==gCM>8CP%st#urPfj=DB|O5*;)6&SJrP(uYI?W$ye!v&OXcPswq8_?j{aiB5*B0=iQgCZKyt6)?khZ+qVpwOK~ul&l"
    "jqDQ7cYNexheo_h9_!g$pqLpsKxDPkO(B)-"
    "eUo<PpuCUHoY+XK4^RQ6m+k;ZP*JOdxMIkm!iy{jD6$*nC%8S;{nl#6;sS<2m4UjuE^4W(G9cU@jzx5+m*=bpL!Bb$JC+iCW6pUh"
    "P&kt(d_VSXS1xUs1QtZcvGA*MiyB{2ll!W9ui%!&}(Yu0SrJhNvbp$;_!6eUM1n#JA_7wGy5)oe&o=m!2pq_Wq_-ohoq=C+NK_Kt"
    "Cmz54qC7yklKO9KQH000080000XP=>gV75M`I0O<+<02u%P0B~VrYh`jTcWG{9Z+CMoF)=Q1YjQ4VV{ElnZExE)5dL1E|KT7E@R!"
    "<-"
    "+oo8vWq_BZ*s!KE;=Fu_0)eK^77>b6`C`W#_TNW}qAg45;C+~2ST^su<MH7=M^=PBp@P3&zXDMB)iQ;7R&l#xLWfa+Vq2kF!+HD<"
    "prut5!3`xVW(vC)QCW@)q6<c)s>Z=1iSRWl&7|<~bC`@KqtnLpw|}`W_j&zlO%x*wj*t**q!q*%6fPNJiX=>JTv!)G8^y$`=S3^4"
    "+d%O730p2u`LP_A#B$@t-uGN{rk^s+{=}?Y92Mfj>FK)<y)Y|_+PH+Z-bj^q0zoTt#~=#L3|ss47-"
    "jJrv8+ZVNQu3q_L25UC5luP$x9}ZUO1*@Mhm1*+LlML=^c)yzQj_h?Xl#2Kl%8!7eZQ7S(D|i0I6}oj+$3*n4v{>JVU=UKj*b$pC"
    "*H4b^Nl|WpC;Zwh>Aa1Tl1^CXj5H$mK?7lS$*bkkVvMK_wA6#OE9y67u7QF!NJ<C67C_AAr{5);1}1Ei0O5OU6;dq5Z+-"
    "J?bgzvGL$!fxP39Tu*1SY<_ujI}3qbhE_02-2Sv-Zau0D2q!`4KIh<P_NIC>qSX43whBEIg{L{wNUg%mFS~{Yx$MlQDi0z>^9ltj"
    "Vtn6eo8Q*9T3jU0nYZh#l)2wJ-"
    "v@lmdMyQ#+_BiDF@|pos<V!^DMGC}WVZ$N+u&hOh*hR=#k4`!g(GZ9xUOdmB72eCo&G$otE3jLYYLrcM{nlKpA%DaamA>TS}x6fD"
    "A$@4U0CD(h=Xc%;7V>>k1vq(5k4afzsQ-Az6xP@(IC@gj%N6qn*xS2w`91VUlDPZrd(3O3#m<-"
    "&YegY#WbCAE;qLV1y$S1I5LKJgj<B~YBqj={}RfYB29lLn$d2QxSBfWv4*jM$q9^?FwUVmdw({8F@=Fw0o+}|f@lO*k`;O-"
    "R2&Ts(&Ug9!%B1{M_S&U1YPJSR(Z-"
    "QLiYvP+S=NV&y`fBy|uB{T5Ybo^DR@|gJS>c*T~M~aZTrXsg@d(N7cgKoo5HA!=r8wZW9nV_}Fj|?D0T*Ay_mut#e@+&qIF<T~ya"
    "CG5j9w8|tXlP9MD^K&9lG`5TA3*|bVCi5D0qI1|3eAL0!qpy+ZHN}*s2pNkWMTrQJ0JJhw)*&6H0bM@^qFx#dA2fzOQ`N~z`{Ets"
    "J_tWdkG~MYZO&bNlmzy-"
    "buu7pYci~D@+qhgwF>s>syfi1&ERsIFR7$F8sGGS{lrVgIA%$VWVk@<%i2o}uCnGuacZ<({G%9IuGI*JuIQ_-hZkjZm5n&2cX&R5"
    "9(R0ZMZ@vM#Z9pA33_nSKrv5uIA*aXv{qi4BO9KQH000080000XP>M1JI{OF!06QN501f~E08(Laa8_+hVPY<Db8RubS#59QHWL0"
    "GApe07j9VM1gzW(>dI1cq<2bu1;@Ggf>EW_Lp-6PhMiO0;a+15|zuyc=NtCQO?p^M*z-A-O3?I(>%!X9?p%N@sQ=U-"
    "bUsE9&&&g$^s8q*Cy@?Q9jA8{Z=Yp=Npm|Kmka(fu8}In&_-Iw+`ZM_qvKG;1a~a)TM$f!Z<X^`}1fH95mZVgjvOHn=eSdIkUT-"
    "21W&Ilo$LIIAJz!gKu2A;b$u|^qoxwYAfQKM`Pngd)7qeg<srBv22^@J|q$&Q^F9i(jp&J<&Qt^!6{YGPT`^kdAN1xMphDLf#GLG"
    "UkZIS%US?=Rm7K#@mk>@Z8n$TRaD3yDdY9fdAa{>CU`QK#yc8?5x{U(T0_LQZL$crqxr;<2Nhe)Q09IgeGMXKa}E@6mVwjysF)y)"
    "P(4o|3}docZe9%+aiwk7AOeCsHML=MwDiXW&rgz4KxliD8veWE*J=4k<#<RN1GjiGg9%w(Lf?2T(18QhSTKU-kFaH&9titZD%1|n"
    "Y~Rq&hSxn+MjK6+^c?=ONWs>AnZpgJgWYalmsd_ffz{b`gZk>cVRLrRH)4sLrF`KC}a9fsc>%2cHVyo<}la&_A~qZ_#4ko;sm)F}"
    "dxK{&vdaFa4+6ajzhms*seV=L0Pv;*QKhAaB$UnrUp{rB>DL&+HvfE%&-=UhPUv)Z*M{Xu4h@~<EXRf^R>oI3-"
    "}nCDw6)ROyJyS~A1uki;7A#(zWLV;GiK|aZ2j+!T5m*+pVO*WDeWNMpz0i@!36vtG`gKSr63^n2B;3)mi8bp?XEp#fsp2GQc_9r1"
    "r0blxzKv@npYG_Wa1%D)-2I60nIe(-gT+=iq+LH-ri{LR33Mxudngm`$VG0!Nh%*4t!CN4p>g?*A#F2{Ed*Cps50A8h*j-"
    "8i2hhN4$?kI>ev$Zr=K&@%a*;DksqCL7B6J-JHu8HyQ@VvnO1=YTnrmi)g${Lg2k{PK1JdjFehns1F&GymPC+u{*uiU&SC-"
    "9o1$gJ;nVOP3>?qTI$z6(RyT%erjqyt(CTM}}^aV{r>I$Vzu;K;iDpKSFsOc49AKtLSiV3M&{?l{L8A9pXa0rdDE{S9>bSEJ=B77"
    "zh?G0omuw4dkgHZv^M5IkR4{QG0gRZ_}=yMYMV+%J*PWE5Fc{M>*A#(SIZ5OiX<y`Pgt16^%A!w+5<1jzkpNq9Trk(>=@NLii%}K"
    "#ffj|&8YG6ghG8$aq3l6ZvmO%st(@4lQsP5#%6|v-};d0S$i|xn`RwD<<pDVHCMwAh5(GAMXv0^!-"
    "qlWYY#Qp=`p9@MmWwxz@MFp)g2F)_iEj@)00C#xL8e1iT1>JDT@FNEDpD(wNS)p)MMb8ybl6+=rL09d{E8t*|*N6U*r(0@ct_f!l"
    ")Ft>&l-d@io&4W><l>>(`?Oi0RkzCbMFq)*S?|u+<3Is{A-"
    "Bv6nsK<Txyb@OSJD!`!L_%Db_lV&7StQuhW{_*o<X`vc@7Nz?**ff)FE~I>qsOi%O9k*k4EHVyvtFzoc#S_Ii8(Oh!5N!yRzAs7i"
    "priw>hFx1*vuE<Sa+Nag~NlgVi5f?Z5yPKj<P<;ZCT6xr#LW>`=s=sD*J!sL+yvHW2m-"
    "60nh9Wm_lXzCfXu)RhbEo?1(Akx%{l0$Qc1^f9?h0ItWu1pdLHI}rGWKE-"
    "K~Q0%`U<U}%fhuhG+$f!W=*LKhdIxd3GiVKSR>;v8u>erTP4~L$|Tx#b;L{<j-$;pMpK%0qQ)-"
    "WK1Fx1edAT0ePwhrl@tJNlXA>vkO8BcU&w3rg8hme-F%QrZ+$L!%m<aMv&UjkwgrH0oc(Vuj-xunr*=kE9%o|*bxQ-"
    "*_nu#>9XXUsRx_MlFrXO0>gIx!fU0*%Y=Q$Pb($F&<t=rzuEj%$HvIN+->A0-"
    "eZqjv}e+zlKW1}zK;TdmxX)yZcsB>Fq~eg{%ZsvnaAhO!`sN;~uxqxqb`7=?{^^@(N?ONX9-"
    "hQQxuej43<N_iZmIH!9MNLj|5WSEgk3Q*Qp^>!Wq5Dj)}5&FtzHZdRq?{(u=&h{Uf4Q9X%&c)7&>nOkPG~G+H#_g#arvx;clP{Ce"
    "*?&{v+RD&E??jZx>sDXhLSzfJ6;Rf1WPeXMc%%`%Q*nFHoMH#o!X@a|hh`E&7F9C{mV)W|U$bn@zE{WjZmQK@`YT)>r*@isyPhn<"
    "i`kXeWCq4&-"
    "f^X3b+D@iv)^bO34QTniKwc&#QPY)AFmqi%AJAef@nYDVCe0cTPqozqiWTflY~>VE5MS5rg!A;Xnfy}*);k3aPtgHpK$iYCfe&~s"
    "Et??l<Rnx!0ON0^OjdD4;wny?H~)+(O-"
    "Y~5y`Y+&LL@jiR7BJH3d03z2`9ZtuqpS83E5AKtgAMt1A^WQ8m0~+gCPmj&0Fu&{_Bj#wX8-"
    "^42;sVrENGFOp0R{@+YZ*V8MYI(%9>U@g$A|Gl%mT*7n-xeEqeo+sE<{_W$(_B@r)DACO-"
    "%+Y7ynaBg}*jE)_@yB44B$m71l4c`2;f?myuD9?Cd7~L=P1Y@9Y=!1wXn*&Onut{wq?mfa;aqojW7m{_k#G3}t#*xmDZV<_4`abL"
    ">J;kY1Nsonw<qJ-bpCZYSzL{#6Y!?DmxAR}ZcnUmw}|a*4e`+qY>Cl>ZCg}pp@z9{G;4Rlp^Aj^!<5nu-"
    "q;xahmOhPagD2@{;ti5pQ_p|Do3#y%vreFK!Jp&6WJXcmf_43CC@kvz~p1>_klb@Y~viz@<(ZYV!CTarPYPq9zsv@e+tHGxl!bG("
    "_e?mHnVF@Tv<0g^zGSO+k2Zes)BtNnEzbCGVRS)D{rT>LC5PjbO{bO!}ik73U7mOJOCf7=UvH8&;8=Sw|XHy#*<t1?1yH}+q<%8s"
    "JKkalPA4So${ne>6B)7SRBqvulQt5?CorpJ!?d-`M*om>sS5<qx$~JYP|ZsZ|_+Vy|R9*vAtGmDvGw-LtKFK{TonA0|XQR000O80"
    "01FS#Zj3=?*;$>%MAbk2><{9Qbj>TO+_wkWQ|wdZrjWey$_Ig7$61O3L+Z^anL5{g>0vefVdWH*X@M?b44zxt;k(|`y)j~F8UgMy"
    "*^3L?5=1fDA3+mB=>Lj%sFSqZ|H8ZTG3yXZp_}%*%>|Fkd?g@PEs${uV1}>^{`Qnp9w#HBWbj1r+V4RW}4XvFR3*)jvqI>utI6)<"
    "v{!+`d-?SmY%j!j*jq-O>HMhI48X$qp7<3_;e@6@p1Sn*43QWLG=x$QjKHuX_RX|b+7z}R-"
    ")cYOF}pF<uFQHJkH}wZ6$)@#f@^Kabn#|JhrX0QrAj%{CyjPmOE(=<Z7vfRi>l|Tp}J2XW-Uq7=q^wK9LJ`EuCvaPuSf9E*xPo6-"
    "ap5%xS*?Hq;9IZKhExJ+Q!s7_x}N0pIJ5thb|4+SB@gJz5cZUoz-#-"
    "q5X<g;#^5jln^{D2zOE7c{lj3=<qHvzPXMBLV1nd6vR=wN<0XxxWNN>F6(uOH$s+zMT`UiL1CHT%=mkQZ^jCXquGcI#|HuNz}Co`"
    "1OWnv*UtAGbpW`x569iX0!P*!H!0y`I<Q?XXV*>`TjIFH1?rWnn%iW3cA58WF5K2RdjCz&c9K$HO{pD-"
    "~ap<b~H9ZPq+7%SIe7gdRLx*pb-a%E>i#(J01*7uBE5@FN@;c`G=pGaJ5>jmIcyp4<nLA9fQN;4eqK$ACa%BYGgzmBl`MP`Q(l1-"
    "P3L;pn<2QRy<SvLlzTL%h8?1b-aApMgX<kPj~LD2_p@1So5xGjBs;2-"
    "fX2tl3FX>W}Z?^d#h5k!C|$l&4@^6Go<}i*K#(a+8|gRgjYtFwD9@7Z=Q^86gUhnt4<ey`8QxUb3oZBRwT*#-"
    "_9rIh~UkDeQM<HKsM-<e2}}RjT8-"
    "7;(pY)K?t8n8_cnoY9p~muyN$mW60nPN5;BIv^w(ng4LW3z!ZZpS!Bs!Bz@kAKHZ5fkqzvl2F|czDE{!aXvE>v06y~+I1vJq)5?<"
    "W5|;6lC}H7=!}nR_AKnr+a-ZS^Tv$s6=<l-jE}aJ-"
    ">Y0>&1H<|Kd7S;<Xz?rM4E>RQVh6YvX^{h6I>X$cVgb__{mT`<Dwqx5{ipSRmixH=0--NCoU|PKtOSV8hnDe)KizKxIG#SH=ZS<2"
    "=<@!SoC&s$7*3-"
    "4wVTBKS$DkxSl>RpKgIJT6YaiNdYdfeDA0(Q3j?51yvT;ACAfihFjp5fXJrjCCOTy?(nh#V+A7;aw0Gu=qicywq%+^m>0Z|Cju*!"
    "GIqj77LG<*nx?w%TG=%pO&e2eBz+9Nti5(@$W7_1|gxg(TP;<~?P&GY%x%%6Yk!+=r2qzT(e=J}J-"
    "DdeeKvXxvTlMV+7l?o*JEtKIM|pkZvF~)BOAUReO9Ngq&%g6PQ52N_@@o~zT;bE7vSLmY5UmeNyjB2db?_Ub=d3}ze+g^4{JPAWj"
    "8+~CaKn2opl*DNzTlGA^svb0FxBZMuf(LFdC9#PUQl|O<@bv1pk;lHOv@oSE;<8>-D#fEZei>!=)?Q1tlTLRzz@-"
    "#_7QnXldCAAgrV%XSXZEOUk(i_MO8|@t8$`2W(N}^KnO;EXM8_Lr6cka=TA)O6zVLB4i{*ypqzX84bV=K*c-"
    "d$<GhuU%Ua!shTns(%`hm>Oy_e^6D^atK?dNooi^;SErNE5;;FP`ON9xgW2%fDbEQfd<SwEx8vcu0DQon=aVR|o??8TORjXtY(hK"
    "k@n0e|S+|SuWe2p9#dR-%_1D8<j72W@&Et_Yh#`1u6;Nf9K@7}&m&{V%e0qFgvidwmY;Cr98PB-gKms%SxS4i_qEr03Yo@`oHl}N"
    "a0LaGZdJr4>5c-4UBiQPqHA!is4q#C5IDP}p*RqCkl4n1v8I;z}Cah)3DAqtx3LNGvCB-"
    "U7LewZg(A1!RB<o@ITR{JHGX@9KsRNQinctDA`LV2LG_ml3g3<$vz=wL{(j3{^7FvnI-FeAsX?qNqGYHg9*G~)iO;3=4yWxR-"
    ">xm>Ht$+EJkMB<1pW)!3iacLs^QByS#h+w*@5KoPHR87Rd;)2iX<G@oKa8LVWH_yA_8CX2WujP2CVpT@-"
    "P@qGu*}+&AiKJDwsK;TM=*q1;F{Ir5J0ub}u8vJY=42Eix*G5)HbL`T{HN9^T{ri0{LcUyrBRI%<%xBX>wUfDR!cXT*gjazP_q>*"
    "uaYh+oalp_0$|EHYJ!cWf(K<>4Spv%XTH=dVz?{&QL2D3@{(?28-"
    "#lr)XE6I$SGrWRPj1Y>0|kPM!DwqSp1&3N8vYifg{uN{i@WYBx6JEWUm)?tzbN`H+BG??Sh4RBvShyP)h>@6aWAK2mk;8Ay5}Y6f"
    "-3R008U>000~S002^DXK8bEWpXW2VQ_F(ZA@WeQe|^>ZDlTSb1|J&TTkOS6n?MN|6o~tNVGVDw-wSz!<1#{ER>1>^FS*w$!Rg0*c"
    "sbtr(*f<d+c1A6n0m;d8llk`**%`dOyz74D1&nQz2JDxEKx!u6Z5|2L!)+V>P}nMi>0)S}99D5qf$&zve}8m*X2f*wed)LK$I|-"
    "a7TZ^nS4z#R*8Rg+fQ41G>~;p6LOhg$5yw<yi))yKB&;bceE7X`TWNTUQ%llV=wwS8Es!!r@>zh{3WLV<h%cr9jvnXd{#)7u<re!"
    "@=k`t(87WEI!UOEJ1@zz!ei)RnXyJk{3!_hSp^UB>1L;WHWA`$!HeGi57+R)zh}{s4)2v4GB9_Isuo%2s6GyuigwjpZ`9-"
    "J)XyEX*XQM{8A)Z8NAKEBi3qT=HpUh8n(`LeqEVkGNU!mN|^H8XV`|k22<uvE|w&y>kr9mg-dm16ASrFs{*v$lDdL!Ud(&#1YjLx"
    "NGvi;DBF&ev_h6pxz=DyEr)|QSEY;1Bto&*={AwQcdX!kauvDYi{s<3V9&}dbGP8{L5`w%6wxsBA$_q8Yof6#r6ml0ki#~jeb#D2"
    "=!qp6aAS#*K<+L{!zWEl!#QEFm>;FkkVdpFXq54-"
    "DqWtK9CKhJ)ECtoYgpgVzv}WNb$!vk9qje+jlCYdQNl1$=i(GO=V_61tYwSe<z<?(^Yc7626;^Gzm_6JFs86^ryz`ORO|;Npi>$~"
    "arsouOK^BVehsUbr<io&K*i7<;F<&}Ut#AMDw=tfqT^8^3dn?nzD*zOiCn8cfVC`})iy}*Bj*D_v<;^_PI@U(uN1u)C7ns8R{v(u"
    "WEP>Wk5ad2Y}RPD+Y;;rJrH`}bP|>4Tzc#awZW-"
    "*hAfNVC!#%7NcttR*B#|VTF@LRy~cYrZL!^=@LZ%RNaXxaNJ_s8R3?%w`LZpzF@%y|Dn?Ou=6pTU7QsjCZ#^VSB=C+Is8b(NrQ=|"
    "43Q(>8;vB}EqEVrP!JaQqIn?lt^_Fc@oLzHql8YL9e6QQ^NU7sFvdwRY54VC}V&qS9Ra!R1`l^lk-<QdqJCdeT-JtIGW?KN+k)V$"
    "H5kI<_IR3**;7D+fKQ0udQ{3R`;&Z$FoZLN~*jt-86*q-"
    "9A_tr^e3`0EXUG%{Yda6@?)yY4h%4#1=37VF7Uu4|CbaUl6_rNQjE;x8DSr8U*TPnl_YEfpF_J}Tuby5I1k$g$!YKG?@T)ac&0hG"
    "=K7)6_y$7KWf%|IOw{q$RfbQfDhSGH88!qtQWA(69`oV~md=Rpuj)Y3Um^vhelfKIxZ`w9}^x1T9i1r%2GrKKP{y)riGg&9oAJUy"
    "-19uBj`-"
    "jjbUQe%SG@6HwlO7$qWZ30n%B+d<9vuH)O+FOAh0P#!IM_pBIQR=tO9KQH000080000XP@tzlJR}4F0GtT`01^NI090jjbS+Y0aB"
    "x;_OkrX!aC0%0R^e~zHW2@g#Q$JLkzTSjd3(}6Ayq14v}H;Gk+zydQRO-Z_%*RJ+j(uZz5jjZB!<9X+7PIT&v*B`yWib)IV!Ro%r"
    "9JITx^1H)$f&5(IV*g2!58@C_G>J34K{eX~-"
    "q<ejPk5XjwiMc;;QWdvDyZ?aE)k9~D<Hl48v_m4fV6YSZt9{a(M9f{9YJ$IP9~fJBd=G?#)T)PTL@kCl>Y$P6CN6|6ylU|?OQMwV"
    "W`Hz`V~OoZB14kY+ZauLm`*%E)ArcCkD)EK=TytvfG7cV5ywNwl&1|O^sjYg;N7R_G10yAVJ^BiioI=%q`2r*8$HZFQp)3tf4cY{"
    "%kwmi=!1`2Y@e{{`r1B(2B?!R<&fBe771!}LQ0?M`|Xw48Vh_e`yKb!RXM!tfu=zLM-"
    "d3%V3)G&7Ob|lL?D(D6Z5GEd0Mi$h@9w$_6Dm;(pR#B}6gZcphf%6_;qmd~s;DRi%LaWxXd+T@%$zNnvnP|H6x{qXkt&ZkEtBt4*"
    "ps7_n%(B4qcMz=ma6tU7o%jy4M(CjzHu~TDz3;Z(MtwMw%l9H*`BdmPP&Ou4ODPN{;$P@gQuYe!$!4k&)ZpzbMq4qKu*{LWmS79|"
    ")@EHGJdG-F$g$s10e@2`ZAzem4xl=+d-{??cx=n&V5b^*m3KkBN{NAHTPUcG3eJ?&a&00ei-AMwlHpUv5W4N&uDcX0>r-"
    "TS4pZ#NV4r&L^XF=y!59?k<yA?wzWgNR3#1<!!~V2FF?uScz|`UM1M+3qIMMi;NJjHB?`~uq2H2dnc=?(Hk-"
    "*eD;OA*^wkQLVTc^Z@zU82(V%rbGHL~s-"
    "&3P7g*+Lk_3AXE~|L6o+_#BVl8I*Mkb!k}h&*wrLisMDq%(^7Y$t<>y*j>mz+fMc^IM2Q~e!_2S#!eJ347+yk;oTfj`N(NQ&VBoB"
    "rF^xGchwf$TMXy(=gBm^A12B3VmzNcKP(bgrxVh}`1-"
    "W;alA+;v*~H!boQJKAEu*QoaEuIqPEsY!PwFlbun<NY~USJHP(!l&_EB*v!RnETjqjmjRYpOT6{bj{G5Ks%H_`P4BQw=a~8RM=N4"
    "bTR|7q{-gbDp6AtrUr?~YJ+l#3|&Rh_8bW`El8=(=b8K?PPFs}#B{(Yud#*58i;JYRX?$Jz39qae-"
    "+COr%$4<70iLC7?+$U?$7;(vJ6W00DnW*+N)Y$q>`ffi;P><N=*aWT0VN)GrIoUdgMXIyjs*LJJjy8t;v<uN}m3-"
    "S>A<<WCBeEQeZ(K=X7aWoYr*OgrxRzX&npGONo~$SH>Z&zmt5fNH)-"
    "LVj$LKPzk=M&GOWS2`<!%o*$eLRdN99}OoZY)WH|MtgEqk)Y`tn7}{Oo^B2=#AJO928D02BZK00;m803lGDQt$>S0ssKL0{{RM00"
    "000000000001_0RR9107GnLVR9`}VQ_F(ZA@WeE^u=(P)h*<6aW+e000O8001FS8<J?_i~|4wPzL}2761SM0000000000qybq100"
    "2j2bS+Y0aBx>?Ze(wFb4hb=E^u=(P)h*<6aW+e000O8001FSSUr5=;0gc$#vT9w7ytkO0000000000qyZTQ002pDX>@5}Y-"
    "xIBEmC1{a8_+hVPY<Db1_g$0Rj{N6aWAK2mk;8AyAKHmrUFe001yV000~S0000000000005)`FA)F$Np5y;Yh^7`VQ_F(ZAor(bY"
    "X04RAqB?E^u=(P)h*<6aW+e000O8001FSw!R#dR0;q9$s+&&8~^|S0000000000qya@F002pDc5iECEmC1{a8_+hVPa5eaAj<1Ze"
    "=cTb1_g$0Rj{N6aWAK2mk;8AyDp@^?e8f004>y000{R0000000000005)`(=Gr2Np5y;Yh^7`VQ_F(ZB%7*bWLG&a%p%jaC0$GO9"
    "28D02BZK00;m803lHL<laUz3;+P#Bme*v00000000000001_0TeO-"
    "08V9hEmC1{a6(~oWl3#eXJsyMb1_g$0Rj{N6aWAK2mk;8Ay6leO=x2V0012s001BW0000000000005)`dOiREaA9L>WpXb;b#!la"
    "ZeetEWo~3Hcx`MhbY*RDY+-"
    "a|P)h*<6aW+e000O8001FShPaOv`2zp|=?VY<82|tP0000000000qyZa6003}dV{2t{FL!BfWN&wKEio}JaBFfdXk%<pO928D02B"
    "ZK00;m803lF{G6p*P2mk;(9{>Oj00000000000001_0ZT~$08(Laa8_+hVPY<Db8RtDO928D02BZK00;m803lGtQJF;V1^@ud4FC"
    "WM00000000000001_0di6R08&LkL`_95ZDdeO0Rj{N6aWAK2mk;8Ay5}Y6f-"
    "3R008U>000~S0000000000005)`h*<ytQe|gpb97~LEmC1{a8_+hVPaBcb9HTHE^u=(P)h*<6aW+e000O8001FSpr=7RBm@8eoCy"
    "E`5&!@I0000000000qygt$002~Fb960IVQ_F(ZA@WeE^u=(P)h{{000004FC-QeFFdhJ7NF;000"
)


class WindowsVmLabAgent(BasicAgent):
    ACTIONS = {
        "setup",
        "download_iso",
        "build_base",
        "test",
        "full",
        "cleanup",
        "status",
    }
    SCENARIOS = {"fresh", "preinstalled", "rerun", "upgrade"}
    RUN_ID_PATTERN = re.compile(r"^[A-Za-z0-9-]+$")

    def __init__(self):
        self.name = "WindowsVmInstallLab"
        self.metadata = {
            "name": self.name,
            "description": (
                "Operates the local Hyper-V Windows 11 release lab for end-to-end "
                "RAPP Brainstem installer testing. Use full to provision or refresh "
                "the lab and run all release scenarios asynchronously. Use status "
                "with the returned run_id to monitor it. Actions are allowlisted and "
                "cannot execute arbitrary PowerShell."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": sorted(self.ACTIONS),
                        "description": "Lab operation to start or inspect.",
                    },
                    "run_id": {
                        "type": "string",
                        "description": "Run ID returned by a prior operation. Used by status.",
                    },
                    "scenarios": {
                        "type": "array",
                        "items": {"type": "string", "enum": sorted(self.SCENARIOS)},
                        "description": "Optional scenario subset for test or full.",
                    },
                    "older_than_days": {
                        "type": "integer",
                        "minimum": 1,
                        "maximum": 365,
                        "description": "Retention threshold for cleanup. Default 14.",
                    },
                },
                "required": ["action"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    @property
    def repository_root(self):
        configured = os.environ.get("RAPP_VM_LAB_REPOSITORY_ROOT", "").strip()
        if configured:
            return Path(configured).expanduser().resolve()
        for parent in Path(__file__).resolve().parents:
            if (parent / ".git").exists():
                return parent
        return Path(__file__).resolve().parents[1]

    @property
    def lab_root(self):
        configured = os.environ.get("RAPP_VM_LAB_ROOT", "").strip()
        if configured:
            return Path(configured).expanduser()
        if Path("D:/").exists():
            return Path("D:/RappVmLab")
        local_data = os.environ.get("LOCALAPPDATA", "").strip()
        return Path(local_data).expanduser() / "RappVmLab" if local_data else (
            Path.home() / "RappVmLab"
        )

    @property
    def runs_root(self):
        return self.lab_root / "agent-runs"

    def _ensure_pipeline(self):
        tools_root = (
            self.lab_root
            / "agent-tools"
            / _VM_LAB_BUNDLE_SHA256[:12]
        )
        pipeline = tools_root / "Invoke-RappVmLabPipeline.ps1"
        if pipeline.is_file():
            return pipeline

        try:
            archive_bytes = base64.b85decode(_VM_LAB_BUNDLE_B85)
        except (ValueError, TypeError) as exc:
            raise RuntimeError("The embedded VM lab toolkit is invalid.") from exc
        actual_hash = hashlib.sha256(archive_bytes).hexdigest()
        if actual_hash != _VM_LAB_BUNDLE_SHA256:
            raise RuntimeError("The embedded VM lab toolkit failed verification.")

        try:
            with zipfile.ZipFile(io.BytesIO(archive_bytes)) as archive:
                for member in archive.infolist():
                    relative = PurePosixPath(member.filename)
                    if relative.is_absolute() or ".." in relative.parts:
                        raise RuntimeError(
                            "The embedded VM lab toolkit contains an unsafe path."
                        )
                    destination = tools_root.joinpath(*relative.parts)
                    destination.parent.mkdir(parents=True, exist_ok=True)
                    temporary = destination.with_name(
                        f".{destination.name}.{uuid.uuid4().hex}.tmp"
                    )
                    try:
                        temporary.write_bytes(archive.read(member))
                        os.replace(temporary, destination)
                    finally:
                        temporary.unlink(missing_ok=True)
        except (OSError, zipfile.BadZipFile) as exc:
            raise RuntimeError(
                f"Could not install the embedded VM lab toolkit: {exc}"
            ) from exc

        if not pipeline.is_file():
            raise RuntimeError("The embedded VM lab pipeline is missing.")
        return pipeline

    def perform(self, **kwargs):
        if os.name != "nt":
            return self._response("error", message="The Windows VM lab requires Windows.")

        action = str(kwargs.get("action", "")).strip().lower()
        if action not in self.ACTIONS:
            return self._response("error", message=f"Unsupported action: {action!r}.")

        if action == "status":
            return self._status(kwargs.get("run_id"))

        scenarios = kwargs.get("scenarios") or sorted(self.SCENARIOS)
        if not isinstance(scenarios, list):
            return self._response("error", message="scenarios must be an array.")
        scenarios = [str(item).strip().lower() for item in scenarios]
        invalid = sorted(set(scenarios) - self.SCENARIOS)
        if invalid:
            return self._response("error", message=f"Unsupported scenarios: {invalid}.")
        if not scenarios:
            return self._response("error", message="At least one scenario is required.")

        try:
            older_than_days = int(kwargs.get("older_than_days", 14))
        except (TypeError, ValueError):
            return self._response("error", message="older_than_days must be an integer.")
        if not 1 <= older_than_days <= 365:
            return self._response("error", message="older_than_days must be from 1 to 365.")

        active = self._active_run()
        if active:
            return self._response(
                "busy",
                message="A VM lab operation is already running.",
                run=active,
            )

        try:
            pipeline = self._ensure_pipeline()
        except RuntimeError as exc:
            return self._response("error", message=str(exc))

        run_id = f"{datetime.now(timezone.utc):%Y%m%d-%H%M%S}-{uuid.uuid4().hex[:8]}"
        run_directory = self.runs_root / run_id
        run_directory.mkdir(parents=True, exist_ok=False)
        state_path = run_directory / "state.json"
        pipeline_log = run_directory / "pipeline.log"
        launcher_log = run_directory / "launcher.log"
        initial_state = {
            "RunId": run_id,
            "Action": action,
            "Status": "queued",
            "ProcessId": None,
            "StartedAtUtc": datetime.now(timezone.utc).isoformat(),
            "UpdatedAtUtc": datetime.now(timezone.utc).isoformat(),
            "Repository": str(self.repository_root),
            "LabRoot": str(self.lab_root),
            "Scenarios": scenarios,
            "LogPath": str(pipeline_log),
            "Result": None,
            "Error": None,
        }
        state_path.write_text(json.dumps(initial_state, indent=2), encoding="utf-8")

        command = [
            "powershell.exe",
            "-NoProfile",
            "-ExecutionPolicy",
            "Bypass",
            "-File",
            str(pipeline),
            "-Action",
            action,
            "-LabRoot",
            str(self.lab_root),
            "-RepositoryRoot",
            str(self.repository_root),
            "-ScenarioCsv",
            ",".join(scenarios),
            "-OlderThanDays",
            str(older_than_days),
            "-RunId",
            run_id,
            "-StatePath",
            str(state_path),
            "-LogPath",
            str(pipeline_log),
        ]
        creation_flags = (
            subprocess.CREATE_NEW_PROCESS_GROUP
            | subprocess.CREATE_NO_WINDOW
        )
        try:
            with launcher_log.open("ab") as output:
                process = subprocess.Popen(
                    command,
                    cwd=self.repository_root,
                    stdin=subprocess.DEVNULL,
                    stdout=output,
                    stderr=subprocess.STDOUT,
                    creationflags=creation_flags,
                    close_fds=True,
                )
        except OSError as exc:
            initial_state["Status"] = "failed"
            initial_state["Error"] = {"Message": str(exc)}
            initial_state["UpdatedAtUtc"] = datetime.now(timezone.utc).isoformat()
            state_path.write_text(json.dumps(initial_state, indent=2), encoding="utf-8")
            return self._response("error", message=str(exc), run_id=run_id)

        return self._response(
            "started",
            run_id=run_id,
            process_id=process.pid,
            action=action,
            scenarios=scenarios,
            note=(
                "The first setup or full run can show one Windows UAC consent prompt. "
                "Use status with this run_id for progress."
            ),
        )

    def _status(self, run_id):
        if run_id:
            run_id = str(run_id).strip()
            if not self.RUN_ID_PATTERN.fullmatch(run_id):
                return self._response("error", message="Invalid run_id.")
            run_directory = self.runs_root / run_id
        else:
            if not self.runs_root.is_dir():
                return self._response("not_configured", message="No VM lab runs exist yet.")
            directories = sorted(
                (item for item in self.runs_root.iterdir() if item.is_dir()),
                key=lambda item: item.stat().st_mtime,
                reverse=True,
            )
            if not directories:
                return self._response("not_configured", message="No VM lab runs exist yet.")
            run_directory = directories[0]

        state_path = run_directory / "state.json"
        if not state_path.is_file():
            return self._response("error", message=f"Run state is missing: {run_directory.name}")
        try:
            state = json.loads(state_path.read_text(encoding="utf-8-sig"))
        except (OSError, json.JSONDecodeError) as exc:
            return self._response("error", message=f"Could not read run state: {exc}")

        status = str(state.get("Status", "unknown"))
        process_id = state.get("ProcessId")
        if status in {"queued", "running", "waiting_for_uac"} and process_id:
            state["ProcessAlive"] = self._process_alive(int(process_id))

        log_path = Path(state.get("LogPath") or run_directory / "pipeline.log")
        if log_path.is_file():
            try:
                state["LogTail"] = log_path.read_text(
                    encoding="utf-8-sig", errors="replace"
                )[-4000:]
            except OSError:
                pass
        return self._response("success", run=state)

    def _active_run(self):
        if not self.runs_root.is_dir():
            return None
        for state_path in sorted(
            self.runs_root.glob("*/state.json"),
            key=lambda item: item.stat().st_mtime,
            reverse=True,
        ):
            try:
                state = json.loads(state_path.read_text(encoding="utf-8-sig"))
            except (OSError, json.JSONDecodeError):
                continue
            if state.get("Status") not in {
                "queued",
                "running",
                "waiting_for_uac",
                "waiting_for_sign_in",
            }:
                continue
            process_id = state.get("ProcessId")
            if process_id is None:
                if state.get("Status") == "waiting_for_sign_in":
                    return {
                        "run_id": state.get("RunId"),
                        "action": state.get("Action"),
                        "status": state.get("Status"),
                    }
                updated = state.get("UpdatedAtUtc")
                try:
                    updated_at = datetime.fromisoformat(str(updated).replace("Z", "+00:00"))
                except (TypeError, ValueError):
                    updated_at = None
                if updated_at and (datetime.now(timezone.utc) - updated_at).total_seconds() > 300:
                    continue
                return {
                    "run_id": state.get("RunId"),
                    "action": state.get("Action"),
                    "status": state.get("Status"),
                }
            if self._process_alive(int(process_id)):
                return {
                    "run_id": state.get("RunId"),
                    "action": state.get("Action"),
                    "status": state.get("Status"),
                }
        return None

    @staticmethod
    def _process_alive(process_id):
        process_query_limited_information = 0x1000
        handle = ctypes.windll.kernel32.OpenProcess(
            process_query_limited_information, False, process_id
        )
        if not handle:
            return False
        ctypes.windll.kernel32.CloseHandle(handle)
        return True

    @staticmethod
    def _response(status, **values):
        return json.dumps({"status": status, **values}, default=str)


if __name__ == "__main__":
    print(WindowsVmLabAgent().perform())
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->

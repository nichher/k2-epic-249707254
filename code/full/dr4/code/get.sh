#!/bin/bash
# get.sh IDS OUTDIR TYPE : parallel epoch fetch, resumable
get(){ f=$2/$3_$1.csv; [ -s $f ] && return; for i in 1 2 3 4 5; do c=$(curl -sS -m 170 "https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+$1&RETRIEVAL_TYPE=$3&RELEASE=Gaia+DR4&FORMAT=csv&DATA_STRUCTURE=DATAMODEL_STANDARD" -o $f.tmp -w '%{http_code}' 2>/dev/null); if [ "$c" = 200 ]; then mv $f.tmp $f; return; fi; rm -f $f.tmp; sleep 5; done; echo "FAIL $1 $3 $c"; }
export -f get; awk '{print $1}' $1 | xargs -P 4 -I{} bash -c "get {} $2 $3"

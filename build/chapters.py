# -*- coding: utf-8 -*-
"""v6 新增：摩西五经 187 章「逐章导读」渲染器，与图标记忆地图 #ch-N 精准互链。"""
import html as _h
from ch_gen_exo import GENESIS, GENESIS_GROUPS, EXODUS, EXODUS_GROUPS
from ch_lev_num_deu import (
    LEVITICUS, LEVITICUS_GROUPS,
    NUMBERS, NUMBERS_GROUPS,
    DEUTERONOMY, DEUTERONOMY_GROUPS,
)

BOOKS = {
    'genesis':     ('创世记', '创', GENESIS, GENESIS_GROUPS),
    'exodus':      ('出埃及记', '出', EXODUS, EXODUS_GROUPS),
    'leviticus':   ('利未记', '利', LEVITICUS, LEVITICUS_GROUPS),
    'numbers':     ('民数记', '民', NUMBERS, NUMBERS_GROUPS),
    'deuteronomy': ('申命记', '申', DEUTERONOMY, DEUTERONOMY_GROUPS),
}

def render(book_key):
    bname, short, rows, groups = BOOKS[book_key]
    by_ch = {n: (title, body, christ) for n, title, body, christ in rows}
    out = []
    for gtitle, col, lo, hi in groups:
        cards = []
        for n in range(lo, hi + 1):
            title, body, christ = by_ch[n]
            cards.append(
                f'<article class="ch-card" id="ch-{n}" style="--cc:{col}">'
                f'<div class="ch-hd">'
                f'<span class="ch-no">{short}{n}章</span>'
                f'<span class="ch-tt">{_h.escape(title)}</span>'
                f'<a class="ch-top" href="#p-mmap" title="回到记忆地图">↑ 记忆地图</a>'
                f'</div>'
                f'<p>{body}</p>'
                f'<p class="ch-ch"><b>✝️ 指向基督：</b>{christ}</p>'
                f'</article>'
            )
        out.append(
            f'<div class="ch-group">'
            f'<div class="ch-group-hd" style="border-left-color:{col}"><span>{_h.escape(gtitle)}</span><small>共 {hi - lo + 1} 章</small></div>'
            f'<div class="ch-grid">{"".join(cards)}</div>'
            f'</div>'
        )
    return ''.join(out)

#!/usr/bin/env python3
"""口播稿逐句字幕时间轴生成"""
import re, sys

def split_sentences(text):
    return [s.strip() for s in re.split(r'(?<=[。！？；])', text) if s.strip()]

def timeline(text, chars_per_sec=4.0):
    t = 0.0
    rows = []
    for s in split_sentences(text):
        dur = max(1.0, len(s) / chars_per_sec)
        rows.append((t, t + dur, s))
        t += dur
    return rows

if __name__ == '__main__':
    text = open(sys.argv[1], encoding='utf-8').read() if len(sys.argv) > 1 else sys.stdin.read()
    for start, end, s in timeline(text):
        print(f'{start:6.1f}s - {end:6.1f}s  {s}')

def to_srt(rows):
    def fmt(t):
        h=int(t//3600); m=int(t%3600//60); s=t%60
        return f'{h:02d}:{m:02d}:{s:06.3f}'.replace('.',',')
    return '\n\n'.join(f'{i+1}\n{fmt(a)} --> {fmt(b)}\n{s}' for i,(a,b,s) in enumerate(rows))

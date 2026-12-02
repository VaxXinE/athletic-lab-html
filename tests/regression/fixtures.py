"""Baseline fixtures from local Git history. No network access required.
AL_FIXTURES may point at a directory of exact baseline fixture folders for development.
"""
from pathlib import Path
import os, subprocess, hashlib
ROOT=Path(__file__).resolve().parents[2]
BASELINES={
 'al182':'7c0ce4e15d6829997018a5866d7de86a092d9d3a',
 'al186':'e83d0b6bee59d1a7dd568b86b5e777d6d8dcc1c6',
 'al189':'dc03ae4af9c654129f0361ae6f9ccf3976808c7e',
 'al20':'37b02ebc24050c7462023c40fa1ef46e1ea340a0',
 'al25':'fc893a33504fb4065f39ea1f1a1f2964ee3959cc',
 'al27':'a39f89d2c16f25938739a8a99877adb6a7ea74ff',
 'al29':'9f720e39b486a0a18c6ff7208fc18aa96bdf4dea',
}
EXPECTED={
 'al182':'8ce6362f87a161b262697e0077b29d018ae33062',
 'al186':'f2a3f5e70a833aff8eccfb1f3d53e14316ad6880',
 'al189':'c013492cf742a1258412dfc8e1fdd90cc43fe03e',
 'al20':'b00f1b31ffd2ab7b67a600006b5ff7c8d2f4c69c',
 'al25':'64a4ce68fbfd6a71535783c0d9f562d80f27b346',
 'al27':'5cf7b07fa0195191afae3a48525e137d4cd6820f',
 'al29':'a1755c28e95a72b2f706cff38dc60541b0c289ef',
}
CHROMIUM=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium')
def baseline(name):
    fixture=os.environ.get('AL_FIXTURES')
    raw=(Path(fixture)/name/'index.html').read_bytes() if fixture else subprocess.check_output(['git','show',BASELINES[name]+':index.html'],cwd=ROOT)
    digest=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
    if digest!=EXPECTED[name]:
        raise ValueError('Baseline fixture hash mismatch: '+name+' '+digest)
    return raw.decode('utf-8')

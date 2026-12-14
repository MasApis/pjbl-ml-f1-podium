"""Demo Streamlit prediksi podium F1 dengan Decision Tree.

Jalankan dari akar repo: streamlit run app/app.py
"""

from __future__ import annotations
import html
import math
import re
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import streamlit as st

# --------------------------------------------------------------------------
# Konfigurasi proyek
# --------------------------------------------------------------------------
ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "decision_tree.joblib"
OPTIONS_PATH = ROOT / "models" / "options.csv"
ANGGOTA = [
    "Abdul Hafidz (2401020051)",
    "Muhammad Al Fikri Akbar (2401020031)",
    "Azizul Rizki Mahadi (2401020022)",
    "Farhan Dwi Saputra (2401020013)",
    "Alfa Julyana (2401020007)",
]
THRESHOLD = 0.5
PERBANDINGAN = [
    ("Dummy (baseline)", 0.85, 0, 0, 0, 0.5),
    ("Logistic Regression (tuned)", 0.8763, 0.5562, 0.8684, 0.6781, 0.9253),
    ("Decision Tree (tuned)", 0.8579, 0.5153, 0.886, 0.6516, 0.9287),
]
CM = {"tn": 551, "fp": 95, "fn": 13, "tp": 101}
HYPER = {
    "criterion": "entropy",
    "max_depth": 5,
    "min_samples_leaf": 50,
    "ccp_alpha": 0.0,
    "class_weight": "balanced",
}
CV_AUC = 0.9412
LABELS = {
    "grid": "Posisi start (grid)",
    "driver_form": "Performa pembalap",
    "constructor_form": "Performa tim",
    "constructor": "Tim",
    "circuitid": "Sirkuit",
}
CIRCUIT_NAMES = {}
st.set_page_config(
    page_title="Prediksi Podium F1",
    page_icon="🏁",
    layout="wide",
    initial_sidebar_state="collapsed",
)
# --------------------------------------------------------------------------
# Gaya visual dan animasi F1
# --------------------------------------------------------------------------
CSS = """
@import url('https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800&family=Inter:wght@400;500;600;700;800&display=swap');
:root {
  --red:#e10600;
  --red2:#ff4438;
  --orange:#ff7a00;
  --yellow:#ffc400;
  --teal:#00c2c2;
  --green:#00d68f;
  --card:rgba(10,29,48,.88);
  --card2:rgba(255,255,255,.065);
  --line:rgba(255,255,255,.15);
  --txt:#f4f8fb;
  --mut:#a9bfd0;
}
* {
  box-sizing:border-box;
}
.stApp {
  color:var(--txt);
  font-family:Inter,sans-serif;
  background:radial-gradient(1100px 520px at 92% -10%,rgba(225,6,0,.42),transparent 62%),radial-gradient(900px 460px at -10% 18%,rgba(0,194,194,.30),transparent 58%),radial-gradient(760px 420px at 55% 112%,rgba(255,196,0,.16),transparent 62%),repeating-linear-gradient(115deg,rgba(255,255,255,.026) 0 2px,transparent 2px 19px),linear-gradient(145deg,#030b16,#07182b 48%,#0b2d3d);
  background-attachment:fixed;
  animation:bgShift 16s ease-in-out infinite alternate;
}
@keyframes bgShift {
  to {
    background-position:-70px 25px,55px -20px,0 -45px,38px 0,0 0;
  }
}
header[data-testid=stHeader] {
  background:transparent;
}
#MainMenu,footer,[data-testid=stToolbar],[data-testid=stDecoration] {
  visibility:hidden;
}
.block-container {
  max-width:1180px;
  padding-top:1.35rem;
  padding-bottom:3rem;
}
@keyframes fadeUp {
  from {
    opacity:0;
    transform:translateY(18px);
  }
  to {
    opacity:1;
    transform:none;
  }
}
@keyframes popIn {
  0% {
    opacity:0;
    transform:scale(.92);
  }
  70% {
    transform:scale(1.025);
  }
  100% {
    opacity:1;
    transform:scale(1);
  }
}
@keyframes shine {
  from {
    transform:translateX(-130%) skewX(-18deg);
  }
  to {
    transform:translateX(230%) skewX(-18deg);
  }
}
@keyframes drive {
  0% {
    transform:translateX(-12%) scaleX(-1);
  }
  88% {
    opacity:1;
  }
  100% {
    transform:translateX(1120%) scaleX(-1);
    opacity:0;
  }
}
@keyframes speedLine {
  from {
    transform:translateX(-45%) skewX(-24deg);
    opacity:0;
  }
  25% {
    opacity:1;
  }
  to {
    transform:translateX(240%) skewX(-24deg);
    opacity:0;
  }
}
@keyframes checkerMove {
  to {
    background-position:56px 0;
  }
}
@keyframes pulseGlow {
  50% {
    box-shadow:0 0 38px rgba(225,6,0,.38);
  }
}
@keyframes floaty {
  50% {
    transform:translateY(-7px);
  }
}
@keyframes podiumBounce {
  0% {
    transform:translateY(24px) scaleY(.72);
    opacity:0;
  }
  65% {
    transform:translateY(-5px) scaleY(1.04);
    opacity:1;
  }
  100% {
    transform:none;
    opacity:1;
  }
}
@keyframes growBar {
  from {
    width:0;
  }
  to {
    width:var(--w);
  }
}
@keyframes slidePath {
  from {
    opacity:0;
    transform:translateX(-18px);
  }
  to {
    opacity:1;
    transform:none;
  }
}
.hero {
  position:relative;
  overflow:hidden;
  border:1px solid var(--line);
  border-radius:26px;
  padding:34px 38px 30px 46px;
  margin-bottom:18px;
  background:linear-gradient(115deg,rgba(225,6,0,.34),transparent 46%),linear-gradient(145deg,rgba(10,33,56,.96),rgba(7,24,43,.94) 62%,rgba(11,45,61,.96));
  box-shadow:0 28px 75px rgba(0,0,0,.42);
  animation:fadeUp .75s cubic-bezier(.2,.8,.2,1) both;
}
.hero:before {
  content:"";
  position:absolute;
  inset:0;
  background:repeating-linear-gradient(115deg,transparent 0 22px,rgba(255,255,255,.025) 22px 44px);
}
.hero:after {
  content:"F1";
  position:absolute;
  right:18px;
  top:50%;
  transform:translateY(-50%) skewX(-12deg);
  font-family:'Barlow Condensed';
  font-size:clamp(7rem,16vw,12rem);
  line-height:1;
  font-weight:800;
  color:rgba(255,255,255,.07);
}
.hero-shine {
  position:absolute;
  top:0;
  bottom:0;
  width:34%;
  background:linear-gradient(90deg,transparent,rgba(255,255,255,.13),transparent);
  animation:shine 5.5s ease-in-out infinite;
}
.stripe {
  position:absolute;
  left:0;
  top:0;
  bottom:0;
  width:9px;
  background:linear-gradient(var(--red),var(--orange),var(--yellow),var(--teal));
}
.flag {
  position:relative;
  z-index:1;
  height:15px;
  width:190px;
  border-radius:999px;
  margin-bottom:18px;
  background:repeating-conic-gradient(#fff 0 25%,#111 0 50%) 0 0/28px 28px;
  box-shadow:0 10px 28px rgba(0,0,0,.35);
  animation:checkerMove 1.15s linear infinite;
}
.eyebrow {
  position:relative;
  z-index:1;
  font-size:.76rem;
  letter-spacing:.2em;
  color:#ffd8d5;
  font-weight:800;
  margin-bottom:9px;
  text-transform:uppercase;
}
.htitle {
  position:relative;
  z-index:1;
  font-family:'Barlow Condensed';
  font-weight:800;
  font-size:clamp(2.35rem,5.4vw,4.55rem);
  line-height:.98;
  text-transform:uppercase;
  max-width:850px;
}
.htitle .hl {
  color:var(--red2);
  text-shadow:0 0 34px rgba(225,6,0,.42);
}
.hsub {
  position:relative;
  z-index:1;
  color:#d7e6ef;
  margin-top:13px;
  font-size:1.03rem;
  line-height:1.65;
  max-width:780px;
}
.chips {
  position:relative;
  z-index:1;
  margin-top:16px;
}
.chip {
  display:inline-block;
  padding:7px 13px;
  border:1px solid var(--line);
  border-radius:999px;
  background:rgba(255,255,255,.09);
  font-size:.79rem;
  color:#d9e8f2;
  margin:4px 6px 0 0;
  transition:.2s;
}
.chip:hover {
  transform:translateY(-2px);
  background:rgba(255,255,255,.15);
}
.chip b {
  color:#fff;
}
.race-track {
  position:relative;
  z-index:1;
  height:34px;
  margin-top:20px;
  border-top:2px dashed rgba(255,255,255,.25);
  overflow:hidden;
}
.race-car {
  position:absolute;
  left:0;
  bottom:1px;
  font-size:27px;
  animation:drive 6.5s cubic-bezier(.25,.7,.3,1) infinite;
}
.speed-lines {
  position:absolute;
  inset:0;
  overflow:hidden;
}
.speed-lines span {
  position:absolute;
  left:0;
  height:5px;
  border-radius:999px;
  animation:speedLine 2.8s linear infinite;
}
.speed-lines span:nth-child(1) {
  top:18%;
  width:180px;
  background:var(--red);
}
.speed-lines span:nth-child(2) {
  top:48%;
  width:120px;
  background:var(--yellow);
  animation-delay:.75s;
}
.speed-lines span:nth-child(3) {
  top:76%;
  width:82px;
  background:var(--teal);
  animation-delay:1.45s;
}
.kpis {
  display:grid;
  grid-template-columns:repeat(4,1fr);
  gap:14px;
  margin-bottom:14px;
}
.kpi {
  position:relative;
  overflow:hidden;
  background:var(--card);
  border:1px solid var(--line);
  border-radius:18px;
  padding:17px 18px;
  box-shadow:0 18px 45px rgba(0,0,0,.28);
  backdrop-filter:blur(14px);
  animation:fadeUp .7s both;
  transition:.22s;
}
.kpi:nth-child(2) {
  animation-delay:.08s;
}
.kpi:nth-child(3) {
  animation-delay:.16s;
}
.kpi:nth-child(4) {
  animation-delay:.24s;
}
.kpi:hover {
  transform:translateY(-5px);
  border-color:rgba(255,255,255,.34);
}
.kpi:before {
  content:"";
  position:absolute;
  left:0;
  top:0;
  height:4px;
  width:100%;
  background:linear-gradient(90deg,var(--red),var(--orange),var(--yellow),var(--teal));
}
.kpi .l {
  color:var(--mut);
  font-size:.74rem;
  text-transform:uppercase;
  letter-spacing:.11em;
  font-weight:800;
}
.kpi .v {
  font-family:'Barlow Condensed';
  font-weight:800;
  font-size:2.55rem;
  line-height:1.05;
  color:#fff;
}
.kpi .s {
  font-size:.78rem;
  color:var(--mut);
  line-height:1.45;
}
@media(max-width:820px) {
  .kpis {
    grid-template-columns:repeat(2,1fr);
  }
  .hero {
    padding:27px 22px 25px 30px;
  }
}
.stTabs [data-baseweb=tab-list] {
  gap:7px;
  border-bottom:1px solid var(--line);
}
.stTabs [data-baseweb=tab] {
  height:50px;
  padding:0 18px;
  color:var(--mut);
  font-weight:700;
  border-radius:14px 14px 0 0;
  transition:.22s;
}
.stTabs [data-baseweb=tab]:hover {
  color:#fff;
  background:rgba(255,255,255,.07);
  transform:translateY(-2px);
}
.stTabs [aria-selected=true] {
  color:#fff;
  background:linear-gradient(180deg,rgba(225,6,0,.18),rgba(255,255,255,.04));
}
.stTabs [data-baseweb=tab-highlight] {
  background:linear-gradient(90deg,var(--red),var(--yellow),var(--teal));
  height:4px;
  border-radius:999px;
}
div[class*=st-key-card] {
  background:var(--card);
  border:1px solid var(--line);
  border-radius:20px;
  padding:19px 20px 13px;
  margin-bottom:12px;
  box-shadow:0 20px 55px rgba(0,0,0,.30);
  backdrop-filter:blur(14px);
  animation:fadeUp .65s both;
  transition:.22s;
}
div[class*=st-key-card]:hover {
  transform:translateY(-3px);
  border-color:rgba(255,255,255,.30);
}
.sec {
  font-family:'Barlow Condensed';
  font-weight:800;
  font-size:1.38rem;
  letter-spacing:.06em;
  text-transform:uppercase;
  display:flex;
  align-items:center;
  gap:10px;
  color:#fff;
}
.sec:before {
  content:"";
  width:25px;
  height:5px;
  background:linear-gradient(90deg,var(--red),var(--yellow));
  border-radius:999px;
  transform:skewX(-24deg);
}
.secsub {
  color:var(--mut);
  font-size:.86rem;
  line-height:1.55;
  margin:0 0 11px;
}
[data-testid=stWidgetLabel] p {
  color:#eaf4fa;
  font-weight:700;
}
div[data-baseweb=select]>div {
  background:rgba(255,255,255,.09);
  border:1.5px solid rgba(255,255,255,.20);
  border-radius:14px;
  color:var(--txt);
  min-height:3rem;
}
div[data-baseweb=select] span,div[data-baseweb=select] svg {
  color:#f4f8fb!important;
  fill:#f4f8fb!important;
}
[data-testid=stExpander] {
  border:1px solid var(--line);
  border-radius:16px;
  background:var(--card);
  overflow:hidden;
}
div[data-testid=stSlider] [data-baseweb=slider] div[role=slider] {
  background:var(--red);
  box-shadow:0 0 0 5px rgba(225,6,0,.18),0 0 22px rgba(225,6,0,.55);
}
button[kind=secondary] {
  border:1px solid rgba(255,255,255,.20)!important;
  background:rgba(255,255,255,.08)!important;
  color:#fff!important;
  border-radius:13px!important;
  font-weight:800!important;
  transition:.2s!important;
}
button[kind=secondary]:hover {
  transform:translateY(-2px);
  background:linear-gradient(135deg,var(--red),var(--orange))!important;
  box-shadow:0 13px 30px rgba(225,6,0,.35);
}
.result {
  position:relative;
  overflow:hidden;
  border-radius:22px;
  padding:23px 20px 20px;
  border:1px solid var(--line);
  background:radial-gradient(circle at 100% 0%,rgba(225,6,0,.34),transparent 17rem),linear-gradient(160deg,rgba(17,48,73,.96),rgba(7,24,43,.97));
  text-align:center;
  margin-bottom:12px;
  box-shadow:0 24px 65px rgba(0,0,0,.38);
  animation:popIn .65s both,pulseGlow 3.2s ease-in-out infinite;
}
.result:before {
  content:"";
  position:absolute;
  inset:0 0 auto;
  height:5px;
  background:linear-gradient(90deg,var(--red),var(--orange),var(--yellow),var(--teal),var(--accent));
}
.res-top {
  font-size:.73rem;
  letter-spacing:.22em;
  color:#b9d2df;
  font-weight:900;
}
.ring {
  width:218px;
  height:218px;
  margin:3px auto 0;
  display:block;
  animation:floaty 4.5s ease-in-out infinite;
}
.ring .track {
  stroke:rgba(255,255,255,.13);
}
.ring .bar {
  stroke:var(--accent);
  stroke-dasharray:var(--c);
  stroke-dashoffset:var(--o);
  animation:ringDraw 1.15s both;
  filter:drop-shadow(0 0 10px var(--accent));
}
@keyframes ringDraw {
  from {
    stroke-dashoffset:var(--c);
  }
  to {
    stroke-dashoffset:var(--o);
  }
}
.ring-num {
  font-family:'Barlow Condensed';
  font-weight:800;
  font-size:47px;
  fill:#fff;
}
.ring-lbl {
  font-weight:700;
  font-size:9.5px;
  fill:#a9bfd0;
  letter-spacing:.16em;
}
.badge {
  display:inline-block;
  padding:7px 17px;
  border-radius:999px;
  font-weight:900;
  font-size:.86rem;
  color:#07182b;
  background:var(--accent);
  animation:popIn .55s .25s both;
}
.podium {
  display:flex;
  align-items:flex-end;
  justify-content:center;
  gap:7px;
  margin:19px auto 5px;
  height:100px;
}
.pstep {
  width:66px;
  border-radius:10px 10px 3px 3px;
  padding-top:7px;
  font-family:'Barlow Condensed';
  font-weight:800;
  font-size:1.55rem;
  color:#07182b;
  transform-origin:bottom;
  animation:podiumBounce .75s both;
}
.p1 {
  height:94px;
  background:linear-gradient(#ffe27a,#d9a300);
  animation-delay:.28s;
}
.p2 {
  height:69px;
  background:linear-gradient(#f2f5f8,#9ca3af);
  animation-delay:.14s;
}
.p3 {
  height:53px;
  background:linear-gradient(#e6aa7a,#a0602b);
  animation-delay:.42s;
}
.verdict {
  margin:13px 6px 5px;
  color:#e7f0f6;
  line-height:1.55;
}
.tiny {
  font-size:.75rem;
  color:var(--mut);
}
.path {
  list-style:none;
  padding:0;
  margin:0;
  counter-reset:s;
}
.path li {
  position:relative;
  padding:11px 12px 11px 49px;
  border:1px solid var(--line);
  border-radius:13px;
  background:var(--card2);
  margin-bottom:8px;
  font-size:.88rem;
  line-height:1.5;
  counter-increment:s;
  animation:slidePath .5s both;
  animation-delay:calc(var(--i)*90ms);
}
.path li:before {
  content:counter(s);
  position:absolute;
  left:12px;
  top:50%;
  transform:translateY(-50%);
  width:25px;
  height:25px;
  border-radius:50%;
  background:linear-gradient(135deg,var(--red),var(--orange));
  color:#fff;
  font-weight:800;
  font-size:.76rem;
  display:grid;
  place-items:center;
}
.path li.leaf {
  border-color:rgba(255,196,0,.48);
  background:rgba(255,196,0,.09);
}
.path li.leaf:before {
  content:"★";
  background:var(--yellow);
  color:#07182b;
}
.yes {
  color:#2ee6a8;
  font-weight:800;
}
.no {
  color:#ffb020;
  font-weight:800;
}

/* Grafik sensitivitas posisi start: panel gelap, tanpa latar putih bawaan. */
.grid-chart-card {
  margin-top: 22px;
  padding: 22px 22px 18px;
  border: 1px solid var(--line);
  border-radius: 22px;
  background:
    radial-gradient(circle at 100% 0%, rgba(225, 6, 0, 0.22), transparent 18rem),
    radial-gradient(circle at 0% 100%, rgba(0, 194, 194, 0.16), transparent 18rem),
    linear-gradient(155deg, rgba(13, 39, 62, 0.96), rgba(7, 24, 43, 0.98));
  box-shadow: 0 24px 65px rgba(0, 0, 0, 0.36);
  animation: fadeUp 0.65s cubic-bezier(.2,.8,.2,1) both;
}
.grid-chart-head {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 18px;
  margin-bottom: 18px;
}
.grid-chart-summary {
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
  justify-content: flex-end;
}
.grid-chart-stat {
  min-width: 118px;
  padding: 10px 13px;
  border: 1px solid rgba(255,255,255,.15);
  border-radius: 14px;
  background: rgba(255,255,255,.07);
  text-align: right;
}
.grid-chart-stat small {
  display: block;
  color: var(--mut);
  font-size: .68rem;
  font-weight: 800;
  letter-spacing: .1em;
  text-transform: uppercase;
}
.grid-chart-stat strong {
  display: block;
  margin-top: 2px;
  color: #fff;
  font-family: 'Barlow Condensed', sans-serif;
  font-size: 1.55rem;
  line-height: 1;
}
.grid-chart-legend {
  display: flex;
  flex-wrap: wrap;
  gap: 16px;
  margin: 0 0 14px 48px;
  color: #c8d9e5;
  font-size: .8rem;
  font-weight: 700;
}
.grid-chart-legend span {
  display: inline-flex;
  align-items: center;
  gap: 7px;
}
.legend-dot {
  width: 12px;
  height: 12px;
  border-radius: 4px;
}
.legend-dot.selected { background: linear-gradient(180deg, #ff6b5f, var(--red)); }
.legend-dot.other { background: linear-gradient(180deg, #38d6d6, #087f8c); }
.legend-line {
  width: 24px;
  border-top: 2px dashed var(--yellow);
}
.grid-chart-wrap {
  display: grid;
  grid-template-columns: 42px 1fr;
  gap: 8px;
  align-items: stretch;
}
.grid-chart-y {
  position: relative;
  height: 292px;
  color: #91aabd;
  font-size: .72rem;
  font-weight: 700;
  text-align: right;
}
.grid-chart-y span {
  position: absolute;
  right: 0;
  transform: translateY(-50%);
}
.grid-chart {
  position: relative;
  display: grid;
  grid-template-columns: repeat(21, minmax(18px, 1fr));
  gap: clamp(3px, .65vw, 8px);
  height: 292px;
  padding: 18px 14px 0;
  border-left: 1px solid rgba(255,255,255,.16);
  border-bottom: 1px solid rgba(255,255,255,.22);
  border-radius: 16px 16px 0 0;
  background:
    linear-gradient(to top, rgba(255,255,255,.075) 1px, transparent 1px) 0 0 / 100% 25%,
    linear-gradient(180deg, rgba(255,255,255,.045), rgba(255,255,255,.012));
  overflow: hidden;
}
.grid-chart-threshold {
  position: absolute;
  left: 0;
  right: 0;
  bottom: 50%;
  border-top: 2px dashed rgba(255,196,0,.82);
  pointer-events: none;
  z-index: 3;
}
.grid-chart-threshold span {
  position: absolute;
  right: 10px;
  top: -24px;
  padding: 3px 8px;
  border-radius: 999px;
  background: rgba(255,196,0,.16);
  color: #ffe08a;
  font-size: .7rem;
  font-weight: 900;
}
.grid-bar-col {
  position: relative;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: flex-end;
  min-width: 0;
  z-index: 2;
}
.grid-bar-value {
  margin-bottom: 6px;
  color: #dcecf5;
  font-size: clamp(.58rem, .9vw, .74rem);
  font-weight: 800;
  white-space: nowrap;
  opacity: 0;
  transform: translateY(4px);
  transition: opacity .2s ease, transform .2s ease;
}
.grid-bar-col:hover .grid-bar-value,
.grid-bar-col.selected .grid-bar-value {
  opacity: 1;
  transform: translateY(0);
}
.grid-bar {
  width: min(30px, 100%);
  min-height: 4px;
  border-radius: 9px 9px 3px 3px;
  background: linear-gradient(180deg, #38d6d6, #087f8c);
  box-shadow: 0 8px 22px rgba(0,194,194,.20);
  transform-origin: bottom;
  animation: gridBarGrow .85s cubic-bezier(.2,.8,.2,1) both;
  animation-delay: calc(var(--i) * 35ms);
  transition: filter .2s ease, transform .2s ease;
}
.grid-bar-col:hover .grid-bar {
  filter: brightness(1.22);
  transform: translateY(-3px);
}
.grid-bar-col.selected .grid-bar {
  background: linear-gradient(180deg, #ff8a00, var(--red));
  box-shadow: 0 0 26px rgba(225,6,0,.58);
}
@keyframes gridBarGrow {
  from { height: 0; opacity: .25; }
  to { height: var(--h); opacity: 1; }
}
.grid-chart-x {
  display: grid;
  grid-template-columns: repeat(21, minmax(18px, 1fr));
  gap: clamp(3px, .65vw, 8px);
  margin: 9px 0 0 64px;
  padding: 0 14px;
  color: #a9bfd0;
  font-size: .72rem;
  font-weight: 800;
  text-align: center;
}
.grid-chart-x .selected {
  color: #fff;
  background: var(--red);
  border-radius: 999px;
  padding: 2px 0;
}
.grid-chart-note {
  margin: 14px 0 0 50px;
  color: var(--mut);
  font-size: .8rem;
  line-height: 1.55;
}
@media (max-width: 820px) {
  .grid-chart-head { flex-direction: column; }
  .grid-chart-summary { justify-content: flex-start; }
  .grid-chart-legend, .grid-chart-note { margin-left: 0; }
  .grid-chart-x { margin-left: 50px; }
  .grid-chart { padding-left: 8px; padding-right: 8px; }
}

.brow {
  display:grid;
  grid-template-columns:minmax(125px,190px) 1fr 58px;
  gap:10px;
  align-items:center;
  margin:10px 0;
  font-size:.87rem;
}
.bbg {
  height:11px;
  background:rgba(255,255,255,.13);
  border-radius:999px;
  overflow:hidden;
}
.bfg {
  height:100%;
  border-radius:999px;
  background:linear-gradient(90deg,var(--yellow),var(--orange),var(--red));
  animation:growBar 1s both;
  animation-delay:calc(var(--i)*90ms);
}
.tbl {
  width:100%;
  border-collapse:collapse;
  font-size:.9rem;
}
.tbl th {
  color:var(--mut);
  font-size:.73rem;
  letter-spacing:.08em;
  text-transform:uppercase;
  padding:9px 12px;
  text-align:right;
}
.tbl td {
  padding:12px;
  border-top:1px solid var(--line);
  text-align:right;
  color:#e7f0f6;
}
.tbl th:first-child,.tbl td:first-child {
  text-align:left;
}
.tbl tr:hover td {
  background:rgba(255,255,255,.06);
}
.tbl tr.best td {
  background:linear-gradient(90deg,rgba(225,6,0,.20),rgba(255,196,0,.08));
  font-weight:800;
  color:#fff;
}
.cm {
  display:grid;
  grid-template-columns:118px 1fr 1fr;
  gap:7px;
}
.cm .h {
  font-size:.74rem;
  color:var(--mut);
  display:flex;
  align-items:center;
  justify-content:center;
  text-align:center;
  padding:6px;
  line-height:1.4;
}
.cm .c {
  border-radius:14px;
  padding:17px 8px;
  text-align:center;
  animation:popIn .55s both;
  animation-delay:calc(var(--i)*100ms);
}
.cm .c b {
  display:block;
  font-family:'Barlow Condensed';
  font-size:2.15rem;
  color:#fff;
}
.cm .c span {
  font-size:.74rem;
  color:#d7e6ef;
}
.good {
  background:rgba(0,214,143,.14);
  border:1px solid rgba(0,214,143,.38);
}
.bad {
  background:rgba(225,6,0,.14);
  border:1px solid rgba(225,6,0,.40);
}
.cards3 {
  display:grid;
  grid-template-columns:repeat(3,1fr);
  gap:14px;
}
@media(max-width:820px) {
  .cards3 {
    grid-template-columns:1fr;
  }
  .brow {
    grid-template-columns:105px 1fr 52px;
  }
}
.mini {
  background:var(--card);
  border:1px solid var(--line);
  border-radius:17px;
  padding:17px 18px;
  box-shadow:0 16px 42px rgba(0,0,0,.25);
  animation:fadeUp .65s both;
  transition:.22s;
}
.mini:hover {
  transform:translateY(-4px);
  border-color:rgba(255,255,255,.32);
}
.mini h4 {
  margin:0 0 7px;
  font-family:'Barlow Condensed';
  font-size:1.22rem;
  letter-spacing:.05em;
  text-transform:uppercase;
  color:#fff;
}
.mini p {
  margin:0;
  color:#c8d9e5;
  font-size:.89rem;
  line-height:1.58;
}
.mini .num {
  display:inline-grid;
  place-items:center;
  width:29px;
  height:29px;
  border-radius:50%;
  background:linear-gradient(135deg,var(--red),var(--orange));
  font-weight:900;
  margin-bottom:9px;
  color:#fff;
}
.foot {
  margin-top:32px;
  text-align:center;
  color:var(--mut);
  font-size:.81rem;
}
.foot .flag {
  margin:0 auto 12px;
  width:130px;
  height:11px;
  background-size:22px 22px;
}
@media(prefers-reduced-motion:reduce) {
  *,*:before,*:after {
    animation-duration:.001ms!important;
    animation-iteration-count:1!important;
    transition-duration:.001ms!important;
  }
}
"""


# --------------------------------------------------------------------------
# Fungsi bantu tampilan
# --------------------------------------------------------------------------
def html_block(s):
    st.markdown(
        " ".join((x.strip() for x in s.strip().splitlines())), unsafe_allow_html=True
    )


html_block(f"<style>{CSS}</style>")


def idn(x, d=2):
    return f"{x:.{d}f}".replace(".", ",")


def esc(x):
    return html.escape(str(x))


def label_of(name):
    return LABELS.get(
        name.lower(), re.sub("(?<=[a-z])(?=[A-Z])", " ", name).replace("_", " ").title()
    )


def level(p):
    if p >= 0.75:
        return ("Peluang sangat tinggi", "#ffc400")
    if p >= THRESHOLD:
        return ("Peluang tinggi", "#00d68f")
    if p >= 0.3:
        return ("Peluang sedang", "#ff9f1a")
    return ("Peluang rendah", "#7dd3fc")


@st.cache_resource(show_spinner=False)
# --------------------------------------------------------------------------
# Memuat model dan pilihan input
# --------------------------------------------------------------------------
def load_model(path, mtime):
    return joblib.load(path)


@st.cache_data(show_spinner=False)
def load_options(path, mtime):
    return pd.read_csv(path)


# --------------------------------------------------------------------------
# Prediksi dan penjelasan Decision Tree
# --------------------------------------------------------------------------
def predict_proba(model, X):
    p = model.predict_proba(X)
    classes = list(getattr(model, "classes_", [0, 1]))
    return p[:, classes.index(1) if 1 in classes else -1]


def tree_parts(model):
    return (
        (model[:-1] if len(model.steps) > 1 else None, model.steps[-1][1])
        if hasattr(model, "steps")
        else (None, model)
    )


def transform(pre, X):
    Xt = pre.transform(X) if pre is not None else X
    return np.asarray(Xt.toarray() if hasattr(Xt, "toarray") else Xt, dtype=float)


def tree_names(pre, X, n):
    try:
        names = (
            [str(x) for x in pre.get_feature_names_out()]
            if pre is not None
            else list(X.columns)
        )
    except Exception:
        names = []
    if len(names) != n:
        names = [f"fitur_{i}" for i in range(n)]
    return [x.split("__", 1)[-1] for x in names]


def explain_path(model, X, features):
    pre, tree = tree_parts(model)
    if not hasattr(tree, "tree_"):
        return None
    Xt = transform(pre, X)
    names = tree_names(pre, X, Xt.shape[1])
    t = tree.tree_
    nodes = tree.decision_path(Xt).indices
    items = []
    leaf = nodes[-1]
    for node in nodes:
        if t.children_left[node] == t.children_right[node]:
            leaf = node
            continue
        f = t.feature[node]
        thr = float(t.threshold[node])
        val = float(Xt[0, f])
        raw = names[f]
        base = next(
            (
                c
                for c in sorted(features, key=len, reverse=True)
                if raw.startswith(c + "_")
            ),
            None,
        )
        if base and abs(thr - 0.5) < 1e-09 and (val in (0.0, 1.0)):
            cat = raw[len(base) + 1 :]
            cat = CIRCUIT_NAMES.get(cat, cat) if base == "circuitId" else cat
            ans = (
                '<span class="yes">Ya</span>'
                if val > thr
                else '<span class="no">Tidak</span>'
            )
            items.append(f"{esc(label_of(base))} = <b>{esc(cat)}</b>? &rarr; {ans}")
        else:
            op = "&le;" if val <= thr else "&gt;"
            direction = (
                '<span class="yes">cabang kiri</span>'
                if val <= thr
                else '<span class="no">cabang kanan</span>'
            )
            items.append(
                f"<b>{esc(label_of(raw))}</b> = {esc(f'{val:g}'.replace('.', ','))} {op} {esc(f'{thr:.2f}'.replace('.', ','))} &rarr; {direction}"
            )
    classes = list(tree.classes_)
    v = t.value[leaf][0]
    score = float(v[classes.index(1)] / v.sum()) if 1 in classes else None
    return (items, int(t.n_node_samples[leaf]), score)


def importance_by_feature(model, features):
    pre, tree = tree_parts(model)
    imp = getattr(tree, "feature_importances_", None)
    if imp is None:
        return None
    names = tree_names(pre, pd.DataFrame(columns=features), len(imp))
    agg = {}
    for n, v in zip(names, imp):
        base = next(
            (
                f
                for f in sorted(features, key=len, reverse=True)
                if n == f or n.startswith(f + "_")
            ),
            n,
        )
        agg[base] = agg.get(base, 0.0) + float(v)
    return sorted(agg.items(), key=lambda kv: -kv[1])


def tree_text(model, features):
    try:
        from sklearn.tree import export_text

        pre, tree = tree_parts(model)
        return export_text(
            tree,
            feature_names=tree_names(
                pre, pd.DataFrame(columns=features), tree.n_features_in_
            ),
            max_depth=4,
        )
    except Exception:
        return None


# --------------------------------------------------------------------------
# Komponen visual hasil prediksi
# --------------------------------------------------------------------------
def ring_svg(p):
    r = 78
    c = 2 * math.pi * r
    return f'<svg class="ring" viewBox="0 0 200 200"><circle class="track" cx="100" cy="100" r="{r}" fill="none" stroke-width="15"/><circle class="bar" cx="100" cy="100" r="{r}" fill="none" stroke-width="15" stroke-linecap="round" transform="rotate(-90 100 100)" style="--c:{c:.1f};--o:{c * (1 - p):.1f}"/><text class="ring-num" x="100" y="108" text-anchor="middle">{idn(p * 100, 1)}%</text><text class="ring-lbl" x="100" y="134" text-anchor="middle">PELUANG PODIUM</text></svg>'


def kpi(label, value, sub):
    return f'<div class="kpi"><div class="l">{label}</div><div class="v">{value}</div><div class="s">{sub}</div></div>'


html_block(
    f'\n<div class="hero"><div class="stripe"></div><div class="hero-shine"></div>\n<div class="speed-lines"><span></span><span></span><span></span></div><div class="flag"></div>\n<div class="eyebrow">Kelompok 9 · Kelas A · Machine Learning · Decision Tree</div>\n<div class="htitle">Prediksi Peluang <span class="hl">Podium</span> Formula 1</div>\n<div class="hsub">Masukkan informasi yang tersedia sebelum balapan. Model memperkirakan peluang pembalap finis di posisi 1–3 berdasarkan posisi start, performa lima balapan sebelumnya, tim, dan sirkuit.</div>\n<div class="chips"><span class="chip">Era data <b>2014–2020</b></span><span class="chip">Latih <b>2014–2018</b></span><span class="chip">Uji <b>2019–2020</b></span><span class="chip">Target <b>finis P1–P3</b></span><span class="chip">Hasil balapan &amp; poin <b>tidak dipakai</b></span></div>\n<div class="race-track"><div class="race-car">🏎️</div></div></div>\n<div class="kpis">{kpi('ROC-AUC', '0,9287', 'kemampuan memisahkan podium dan bukan podium')}{kpi('F1-score', '0,6516', 'kelas podium pada data uji')}{kpi('Recall', '88,6%', '101 dari 114 podium terdeteksi')}{kpi('Akurasi', '85,8%', '760 baris data uji 2019–2020')}</div>\n'
)
# --------------------------------------------------------------------------
# Validasi file model dan data pilihan
# --------------------------------------------------------------------------
if not MODEL_PATH.exists():
    st.error(
        f"Model tidak ditemukan di `{MODEL_PATH}`. Jalankan `scripts/run_experiment.py`, lalu jalankan aplikasi dari akar repo."
    )
    st.stop()
if not OPTIONS_PATH.exists():
    st.error(f"File pilihan tidak ditemukan di `{OPTIONS_PATH}`.")
    st.stop()
model = load_model(str(MODEL_PATH), MODEL_PATH.stat().st_mtime)
options = load_options(str(OPTIONS_PATH), OPTIONS_PATH.stat().st_mtime)
features = [
    str(f)
    for f in getattr(
        model,
        "feature_names_in_",
        ["grid", "driver_form", "constructor_form", "constructor", "circuitId"],
    )
]
teams = sorted(options["constructor"].unique())
circuits = (
    options[["circuitId", "circuit", "country"]]
    .drop_duplicates()
    .sort_values("circuit")
)
circuit_labels = [f"{r.circuit} ({r.country})" for r in circuits.itertuples()]
CIRCUIT_NAMES.update({str(r.circuitId): r.circuit for r in circuits.itertuples()})
for k, v in {
    "grid_input": 3,
    "driver_form_input": 0.4,
    "constructor_form_input": 0.6,
    "team_input": "Mercedes" if "Mercedes" in teams else teams[0],
    "circuit_input": circuit_labels[0],
}.items():
    st.session_state.setdefault(k, v)


# --------------------------------------------------------------------------
# Preset skenario untuk demonstrasi
# --------------------------------------------------------------------------
def set_preset(grid, driver_form, constructor_form, team):
    st.session_state.update(
        grid_input=grid,
        driver_form_input=driver_form,
        constructor_form_input=constructor_form,
    )
    if team in teams:
        st.session_state["team_input"] = team


# --------------------------------------------------------------------------
# Tab utama aplikasi
# --------------------------------------------------------------------------
tab_pred, tab_perf, tab_tree, tab_about = st.tabs(
    ["🏁  Prediksi", "📊  Performa model", "🌳  Cara model berpikir", "ℹ️  Tentang"]
)
# Tab 1: prediksi, jalur keputusan, dan sensitivitas posisi start.
with tab_pred:
    left, right = st.columns([1.22, 1], gap="large")
    with left:
        with st.container(key="card_preset"):
            html_block(
                '<div class="sec">Preset skenario</div><div class="secsub">Klik satu skenario untuk demo cepat, lalu ubah inputnya bila perlu.</div>'
            )
            p1, p2, p3 = st.columns(3)
            p1.button(
                "🏆 Favorit pole",
                use_container_width=True,
                on_click=set_preset,
                args=(1, 0.8, 0.9, "Mercedes"),
            )
            p2.button(
                "⚡ Kejutan tengah",
                use_container_width=True,
                on_click=set_preset,
                args=(8, 0.4, 0.5, "McLaren"),
            )
            p3.button(
                "🧱 Barisan belakang",
                use_container_width=True,
                on_click=set_preset,
                args=(18, 0.0, 0.1, "Williams"),
            )
        with st.container(key="card_start"):
            html_block(
                '<div class="sec">Posisi start</div><div class="secsub">Dari mana pembalap memulai balapan. Angka 1 berarti pole position.</div>'
            )
            grid = st.slider("Posisi start (grid)", 1, 21, key="grid_input")
        with st.container(key="card_form"):
            html_block(
                '<div class="sec">Performa terkini</div><div class="secsub">Rasio finis podium pada lima balapan sebelumnya. Contoh 0,40 berarti podium pada 2 dari 5 balapan terakhir.</div>'
            )
            f1c, f2c = st.columns(2)
            driver_form = f1c.slider(
                "Performa pembalap",
                0.0,
                1.0,
                step=0.01,
                format="%.2f",
                key="driver_form_input",
            )
            constructor_form = f2c.slider(
                "Performa tim",
                0.0,
                1.0,
                step=0.01,
                format="%.2f",
                key="constructor_form_input",
            )
        with st.container(key="card_circuit"):
            html_block(
                '<div class="sec">Tim &amp; sirkuit</div><div class="secsub">Konstruktor pembalap dan lintasan tempat balapan digelar.</div>'
            )
            t1, t2 = st.columns(2)
            constructor = t1.selectbox("Tim", teams, key="team_input")
            circuit_label = t2.selectbox("Sirkuit", circuit_labels, key="circuit_input")
    circuit_id = int(circuits.iloc[circuit_labels.index(circuit_label)]["circuitId"])
    values = {
        "grid": grid,
        "driver_form": driver_form,
        "constructor_form": constructor_form,
        "constructor": constructor,
        "circuitId": circuit_id,
    }
    X = pd.DataFrame([[values[f] for f in features]], columns=features)
    proba = float(predict_proba(model, X)[0])
    lvl, color = level(proba)
    verdict = (
        "Model memprediksi pembalap ini <b>finis di posisi 1–3</b>."
        if proba >= THRESHOLD
        else "Model memprediksi pembalap ini <b>finis di luar podium</b>."
    )
    with right:
        html_block(
            f'<div class="result" style="--accent:{color}"><div class="res-top">HASIL PREDIKSI</div>{ring_svg(proba)}\n        <span class="badge">{lvl}</span><div class="podium" style="opacity:{0.35 + 0.65 * proba:.2f}"><div class="pstep p2">2</div><div class="pstep p1">1</div><div class="pstep p3">3</div></div>\n        <p class="verdict">{verdict}</p><div class="tiny">Ambang keputusan {idn(THRESHOLD * 100, 0)}% · Decision Tree · pola historis 2014–2020</div></div>'
        )
        try:
            exp = explain_path(model, X, features)
        except Exception:
            exp = None
        if exp:
            items, n_leaf, score = exp
            with st.expander("🌳 Jalur keputusan pohon untuk input ini", expanded=True):
                lis = "".join(
                    (f'<li style="--i:{i}">{text}</li>' for i, text in enumerate(items))
                )
                tail = f"Berhenti di daun berisi <b>{n_leaf}</b> sampel latih"
                if score is not None:
                    tail += f" · skor daun <b>{idn(score * 100, 1)}%</b>"
                html_block(
                    f'<ol class="path">{lis}<li class="leaf" style="--i:{len(items)}">{tail}</li></ol>'
                )
                st.caption(
                    "Setiap langkah adalah satu pertanyaan jika–maka pada Decision Tree."
                )
    if "grid" in features:
        vals = list(range(1, 22))
        Xs = pd.concat([X] * len(vals), ignore_index=True)
        Xs["grid"] = vals
        ps = predict_proba(model, Xs) * 100
        bars = "".join(
            (
                f'<div class="grid-bar-col{" selected" if value == grid else ""}" '
                f'title="Start P{value}: {idn(probability, 1)}%">'
                f'<div class="grid-bar-value">{idn(probability, 0)}%</div>'
                f'<div class="grid-bar" style="--i:{index};--h:{max(probability, 1.5):.1f}%"></div>'
                "</div>"
            )
            for index, (value, probability) in enumerate(zip(vals, ps))
        )
        x_labels = "".join(
            f'<span class="{"selected" if value == grid else ""}">P{value}</span>'
            for value in vals
        )
        html_block(f"""
            <section class="grid-chart-card">
              <div class="grid-chart-head">
                <div>
                  <div class="sec">Pengaruh posisi start</div>
                  <div class="secsub">
                    Peluang podium jika hanya posisi start yang diubah,
                    sedangkan performa, tim, dan sirkuit tetap sama.
                  </div>
                </div>
                <div class="grid-chart-summary">
                  <div class="grid-chart-stat">
                    <small>Start P1</small><strong>{idn(ps[0], 1)}%</strong>
                  </div>
                  <div class="grid-chart-stat">
                    <small>Posisi dipilih P{grid}</small>
                    <strong>{idn(ps[grid - 1], 1)}%</strong>
                  </div>
                  <div class="grid-chart-stat">
                    <small>Start P21</small><strong>{idn(ps[-1], 1)}%</strong>
                  </div>
                </div>
              </div>
              <div class="grid-chart-legend">
                <span><i class="legend-dot selected"></i>Posisi dipilih</span>
                <span><i class="legend-dot other"></i>Posisi lain</span>
                <span><i class="legend-line"></i>Ambang podium 50%</span>
              </div>
              <div class="grid-chart-wrap">
                <div class="grid-chart-y">
                  <span style="top:0">100%</span>
                  <span style="top:25%">75%</span>
                  <span style="top:50%">50%</span>
                  <span style="top:75%">25%</span>
                  <span style="top:100%">0%</span>
                </div>
                <div class="grid-chart">
                  <div class="grid-chart-threshold"><span>50%</span></div>
                  {bars}
                </div>
              </div>
              <div class="grid-chart-x">{x_labels}</div>
              <p class="grid-chart-note">
                Batang merah adalah posisi start yang sedang kamu pilih.
                Arahkan kursor ke batang lain untuk melihat peluangnya.
              </p>
            </section>
            """)
# Tab 2: perbandingan model, confusion matrix, dan hyperparameter.
with tab_perf:
    c1, c2 = st.columns([1.3, 1], gap="large")
    with c1:
        html_block(
            '<div class="sec">Perbandingan model</div><div class="secsub">Data uji 2019–2020, kelas positif = podium.</div>'
        )
        rows = ""
        for name, acc, prec, rec, f1, auc in PERBANDINGAN:
            cls = ' class="best"' if name.startswith("Decision") else ""
            rows += f"<tr{cls}><td>{esc(name)}</td><td>{idn(acc, 4)}</td><td>{idn(prec, 4)}</td><td>{idn(rec, 4)}</td><td>{idn(f1, 4)}</td><td>{idn(auc, 4)}</td></tr>"
        html_block(
            f"<table class='tbl'><tr><th>Model</th><th>Akurasi</th><th>Presisi</th><th>Recall</th><th>F1</th><th>ROC-AUC</th></tr>{rows}</table>"
        )
        st.write("")
        html_block(
            '<div class="cards3">\n        <div class="mini"><h4>Akurasi bisa menipu</h4><p>Dummy punya akurasi 85,0% tetapi F1 = 0 karena 85% data memang bukan podium. Karena itu F1, recall, dan ROC-AUC lebih penting.</p></div>\n        <div class="mini"><h4>Unggul di ROC-AUC</h4><p>Decision Tree memiliki ROC-AUC dan recall tertinggi, serta aturannya dapat dibaca sebagai pertanyaan jika–maka.</p></div>\n        <div class="mini"><h4>Trade-off presisi</h4><p>Recall tinggi dibayar dengan presisi 51,5%: sekitar separuh prediksi podium adalah alarm palsu.</p></div></div>'
        )
    with c2:
        html_block(
            '<div class="sec">Confusion matrix</div><div class="secsub">Decision Tree pada 760 baris data uji.</div>'
        )
        html_block(
            f'<div class="cm"><div class="h"></div><div class="h">Prediksi:<br>bukan podium</div><div class="h">Prediksi:<br>podium</div>\n        <div class="h">Aktual:<br>bukan podium</div><div class="c good" style="--i:0"><b>{CM['tn']}</b><span>True Negative</span></div><div class="c bad" style="--i:1"><b>{CM['fp']}</b><span>False Positive</span></div>\n        <div class="h">Aktual:<br>podium</div><div class="c bad" style="--i:2"><b>{CM['fn']}</b><span>False Negative</span></div><div class="c good" style="--i:3"><b>{CM['tp']}</b><span>True Positive</span></div></div>'
        )
        st.write("")
        html_block('<div class="sec">Hyperparameter terbaik</div>')
        html_block(
            "<div class='chips'>"
            + "".join(
                (
                    f"<span class='chip'>{esc(k)} = <b>{esc(v)}</b></span>"
                    for k, v in HYPER.items()
                )
            )
            + f"<span class='chip'>ROC-AUC CV <b>{idn(CV_AUC, 4)}</b></span></div>"
        )
# Tab 3: feature importance dan cara Decision Tree mengambil keputusan.
with tab_tree:
    c1, c2 = st.columns([1, 1], gap="large")
    with c1:
        html_block(
            '<div class="sec">Fitur paling berpengaruh</div><div class="secsub">Feature importance Decision Tree; fitur one-hot tim dan sirkuit digabung.</div>'
        )
        try:
            imp = importance_by_feature(model, features)
        except Exception:
            imp = None
        if imp:
            top = imp[:10]
            mx = max((v for _, v in top)) or 1
            html_block(
                "".join(
                    (
                        f'<div class="brow"><div>{esc(label_of(name))}</div><div class="bbg"><div class="bfg" style="--i:{i};--w:{value / mx * 100:.0f}%"></div></div><div>{idn(value * 100, 1)}%</div></div>'
                        for i, (name, value) in enumerate(top)
                    )
                )
            )
        else:
            st.info("Feature importance tidak tersedia untuk model ini.")
    with c2:
        html_block(
            '<div class="sec">Tiga langkah prediksi</div>\n        <div class="mini" style="margin-bottom:10px"><span class="num">1</span><h4>Masukkan kondisi sebelum balapan</h4><p>Posisi start, performa pembalap, performa tim, tim, dan sirkuit menjadi lima fitur input.</p></div>\n        <div class="mini" style="margin-bottom:10px"><span class="num">2</span><h4>Pohon bertanya berurutan</h4><p>Setiap simpul mengajukan satu pertanyaan jika–maka, misalnya apakah performa tim melewati ambang tertentu.</p></div>\n        <div class="mini"><span class="num">3</span><h4>Daun memberi peluang</h4><p>Proporsi podium pada sampel latih yang sampai ke daun menjadi peluang prediksi.</p></div>'
        )
    txt = tree_text(model, features)
    if txt:
        with st.expander("Lihat pohon dalam bentuk teks (maksimal 4 level)"):
            st.code(txt, language="text")
# Tab 4: dataset, pencegahan kebocoran, batasan era, dan anggota.
with tab_about:
    html_block(
        '<div class="sec">Tentang proyek</div><div class="cards3">\n    <div class="mini"><h4>Dataset</h4><p>Formula 1 World Championship dari Kaggle snapshot version 10. Data bersih era hybrid 2014–2020 berisi 2.827 baris; satu baris adalah satu pembalap pada satu balapan.</p></div>\n    <div class="mini"><h4>Anti-kebocoran data</h4><p>Hasil balapan, poin, status finis, dan informasi setelah balapan tidak dipakai. Performa pembalap dan tim hanya dihitung dari balapan sebelumnya.</p></div>\n    <div class="mini"><h4>Batasan era</h4><p>Model dilatih pada 2014–2018 dan diuji pada 2019–2020. Hasilnya belum terverifikasi untuk musim 2026–2027; penggunaan musim sekarang memerlukan data baru, pelatihan ulang, dan pengujian ulang.</p></div></div>'
    )
    st.write("")
    html_block(
        '<div class="sec">Anggota Kelompok 9 — Kelas A</div><div class="chips">'
        + "".join((f'<span class="chip">{esc(a)}</span>' for a in ANGGOTA))
        + "</div>"
    )
html_block(
    '<div class="foot"><div class="flag"></div>PjBL Machine Learning · Kelompok 9 Kelas A · Decision Tree · Formula 1 era 2014–2020</div>'
)

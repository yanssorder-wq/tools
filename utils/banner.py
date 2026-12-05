#!/usr/bin/env python3
# utils/banner.py

from utils.color import cyan, magenta, bold, yellow, green

def show_banner():
    banner = f"""
{cyan('╔══════════════════════════════════════════════════════════╗')}
{cyan('║')}                                                          {cyan('║')}
{cyan('║')}   {bold(magenta('██╗   ██╗ █████╗ ███╗   ██╗███████╗███████╗'))}          {cyan('║')}
{cyan('║')}   {bold(magenta('╚██╗ ██╔╝██╔══██╗████╗  ██║██╔════╝██╔════╝'))}          {cyan('║')}
{cyan('║')}   {bold(magenta(' ╚████╔╝ ███████║██╔██╗ ██║███████╗███████╗'))}          {cyan('║')}
{cyan('║')}   {bold(magenta('  ╚██╔╝  ██╔══██║██║╚██╗██║╚════██║╚════██║'))}          {cyan('║')}
{cyan('║')}   {bold(magenta('   ██║   ██║  ██║██║ ╚████║███████║███████║'))}          {cyan('║')}
{cyan('║')}   {bold(magenta('   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═══╝╚══════╝╚══════╝'))}          {cyan('║')}
{cyan('║')}                                                          {cyan('║')}
{cyan('║')}          {bold(yellow('WEB-RETAS'))}  {green('v1.0')}  {cyan('│')}  Full Suite Termux         {cyan('║')}
{cyan('║')}     recon · scanner · exploit · auth · api · post        {cyan('║')}
{cyan('╚══════════════════════════════════════════════════════════╝')}
"""
    print(banner)

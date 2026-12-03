"""Rebuild aggregate-only dashboard using Python's standard library."""
import csv
import json
import math
import random
from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
START, END, LAUNCH = '2026-10-07', '2026-11-30', '2026-11-17'
EXCLUDED = {'dev', 'labcoach-k3'}


def merged(segments, duration):
    result = []
    for a, b in sorted((max(0, a), min(duration, b)) for a, b in segments):
        if b <= a:
            continue
        if result and a <= result[-1][1]:
            result[-1][1] = max(result[-1][1], b)
        else:
            result.append([a, b])
    return result


def coverage(segments, duration):
    return None if not duration else sum(b-a for a, b in merged(segments, duration))


def is_complete(segments, duration):
    return bool(duration and coverage(segments, duration) / duration >= .8 - 1e-9)


def retention(days, end):
    eligible = {u: ds for u, ds in days.items() if min(ds) + timedelta(days=13) <= end}
    return (sum(any(7 <= (d-min(ds)).days <= 13 for d in ds) for ds in eligible.values()), len(eligible))


def segments(row):
    return [tuple(map(float, item.split('-'))) for item in row['cac_doan_da_xem'].split(';') if item]


def stamp(row):
    return row.get('thoi_diem_vn', row.get('tao_luc_vn', ''))


def in_window(row, start=START, end=END):
    return start <= stamp(row)[:10] <= end


def pct(n, d):
    return round(100*n/d, 2) if d else None


def rate(n, d):
    return {'n': n, 'd': d, 'pct': pct(n, d)}


def button(row):
    text = ' '.join(row['cau_hoc_vien_viet'].casefold().split())
    return text.startswith('giải thích giúp mình đoạn này trong bài giảng:') or text.rstrip(' ?.！!') == 'vì sao mình chọn sai câu này'


def build():
    data = {p.name[:2]: list(csv.DictReader(p.open(encoding='utf-8-sig'))) for p in sorted((ROOT/'data').glob('0*.csv'))}
    learners = {r['ma_hv']: r for r in data['01']}
    kept = {u for u, r in learners.items() if r['nhom_lop'] not in EXCLUDED}
    known = {u for u in kept if learners[u]['nhom_lop'] != '(không ghi)'}
    duration = {r['video']: float(r['do_dai_giay']) if r['do_dai_giay'] else None for r in data['03']}

    def active(ids, start=START, end=END):
        return {r['ma_hv'] for k in ['02', '04', '05', '07', '08'] for r in data[k]
                if r['ma_hv'] in ids and in_window(r, start, end) and r.get('su_kien') != 'logged_out'}

    def pairs_for(ids, start=START, end=END):
        result = defaultdict(lambda: {'segments': [], 'ended': False, 'opens': 0, 'rows': []})
        for r in data['04']:
            if r['ma_hv'] in ids and in_window(r, start, end):
                p = result[r['ma_hv'], r['video']]
                p['segments'].extend(segments(r))
                p['ended'] |= r['su_kien'] == 'video_ended'
                p['opens'] += r['su_kien'] == 'video_opened'
                p['rows'].append(r)
        return result

    def video_stats(ids, start=START, end=END):
        pairs = pairs_for(ids, start, end)
        valid = {p: v for p, v in pairs.items() if duration.get(p[1])}
        complete = {p for p, v in valid.items() if is_complete(v['segments'], duration[p[1]])}
        ended = {p for p, v in valid.items() if v['ended']}
        viewers = {p[0] for p in valid}
        return {'pairs': len(pairs), 'valid_pairs': len(valid), 'missing_duration_pairs': len(pairs)-len(valid),
                'opens': sum(v['opens'] for v in pairs.values()), 'viewers': len(viewers),
                'coverage_completion': rate(len(complete), len(valid)), 'ended_completion': rate(len(ended), len(valid)),
                'completed_people': rate(len({p[0] for p in complete}), len(viewers)),
                'ended_people': rate(len({p[0] for p in ended}), len(viewers)),
                'ended_but_low_coverage': len(ended-complete), 'complete_without_ended': len(complete-ended),
                'raw_play_over_100': sum(sum(b-a for a,b in v['segments']) > duration[p[1]] for p,v in valid.items())}

    a = active(kept)
    after = active(kept, LAUNCH)
    chats = [r for r in data['05'] if r['ma_hv'] in kept and in_window(r)]
    snoop = [r for r in chats if r['agent_tra_loi'] == 'Trợ giảng Snoop']
    ai_users = {r['ma_hv'] for r in snoop}
    no_button = {r['ma_hv'] for r in snoop if not button(r)}
    entries = [r for r in data['07'] if r['ma_hv'] in kept and in_window(r, LAUNCH)]
    writes = [r for r in entries if r['che_do'] == 'viet' and r['hoc_vien_viet'].strip()]
    writers = {r['ma_hv'] for r in writes}
    note_events = [r for r in data['08'] if r['ma_hv'] in kept and in_window(r, LAUNCH)]
    openers = {r['ma_hv'] for r in note_events if r['su_kien'] == 'so_hieu_bai_opened'}
    re_reviewers = {r['ma_hv'] for r in note_events if r['su_kien'] == 'so_hieu_bai_reviewed' and r['che_do']=='viet' and int(r['lan_nho_nhan_xet'] or 0)>=2}

    # AI read all 104 Snoop feedback records. Row numbers refer to original CSV, excluding header.
    # Outcome is judged from feedback, not a human-validated knowledge assessment.
    core_correct = {1,4,8,9,14,15,17,29,30,32,40,42,44,45,51,78,80,81,82,85,86,88,97,100,104}
    incorrect = {6,19,20,22,24,27,31,36,37,48,53,55,64,67,69,74,75,76,79,83,102}
    labels = []
    for i, r in enumerate(data['07'], 1):
        label = 'unreviewed' if not r['snoop_nhan_xet'].strip() else 'core_correct' if i in core_correct else 'incorrect' if i in incorrect else 'partial'
        labels.append({'source_row': i, 'ma_hv': r['ma_hv'], 'ngay_hoc': r['ngay_hoc'], 'module': r['module'],
                       'y_chinh': r['y_chinh'], 'che_do': r['che_do'], 'label': label})
    with (ROOT/'work/2-notebook-outcome-labels.csv').open('w', encoding='utf-8', newline='') as f:
        w=csv.DictWriter(f, fieldnames=list(labels[0])); w.writeheader(); w.writerows(labels)
    good = [r for i,r in enumerate(data['07'],1) if i in core_correct and r in writes]
    good_users = {r['ma_hv'] for r in good}
    ns_weeks = []
    for lo, hi in [('2026-11-17','2026-11-23'),('2026-11-24','2026-11-30')]:
        ns_weeks.append({'start': lo, 'end': hi, 'people': len({r['ma_hv'] for r in good if lo<=r['cap_nhat_luc_vn'][:10]<=hi}),
                         'ideas': sum(lo<=r['cap_nhat_luc_vn'][:10]<=hi for r in good)})

    days = defaultdict(set)
    for r in data['04']:
        if r['ma_hv'] in kept and in_window(r) and any(b>a for a,b in segments(r)):
            days[r['ma_hv']].add(date.fromisoformat(stamp(r)[:10]))
    for r in chats+writes:
        days[r['ma_hv']].add(date.fromisoformat(stamp(r)[:10]))
    ret_n, ret_d = retention(days, date.fromisoformat(END))
    person_weeks = defaultdict(set)
    for u, ds in days.items():
        for d in ds:
            if date(2026,10,12)<=d<=date(2026,11,29):
                person_weeks[u, (d-timedelta(days=d.weekday())).isoformat()].add(d)
    first = {}
    for k in ['02','04','05','07','08']:
        for r in data[k]:
            if r['ma_hv'] in kept and r.get('su_kien') != 'logged_out':
                first[r['ma_hv']] = min(first.get(r['ma_hv'], stamp(r)[:10]), stamp(r)[:10])
    eligible = {u:d for u,d in first.items() if START<=d<='2026-11-24'}
    activated = set()
    for p,v in pairs_for(kept).items():
        u, video = p
        if u not in eligible: continue
        deadline = date.fromisoformat(eligible[u])+timedelta(days=6)
        segs = [s for r in v['rows'] if stamp(r)[:10]<=deadline.isoformat() for s in segments(r)]
        if is_complete(segs, duration.get(video)): activated.add(u)
    sessions = Counter(r['ma_hv'] for r in data['02'] if r['ma_hv'] in kept and in_window(r) and r['su_kien']=='session_started')
    latency = sorted(float(r['do_tre_ms'])/1000 for r in snoop if r['do_tre_ms'])

    def compare(lo,hi):
        act = active(kept,lo,hi)
        ai = {r['ma_hv'] for r in snoop if in_window(r,lo,hi)}
        lat = sorted(float(r['do_tre_ms'])/1000 for r in snoop if in_window(r,lo,hi) and r['do_tre_ms'])
        return {'active':len(act), 'ai':rate(len(ai),len(act)), 'video':video_stats(kept,lo,hi),
                'latency_p95_seconds':lat[math.ceil(.95*len(lat))-1] if lat else None}

    # Timeline bins use union overlap, not max seek position; unit is person × video.
    bins = []
    pairs = pairs_for(kept)
    valid = {p:v for p,v in pairs.items() if duration.get(p[1])}
    for i in range(10):
        n=0
        for p,v in valid.items():
            length=duration[p[1]]; lo=length*i/10; hi=length*(i+1)/10
            overlap=sum(max(0,min(b,hi)-max(a,lo)) for a,b in merged(v['segments'],length))
            n += overlap >= (hi-lo)*.5 - 1e-9
        bins.append({'from_pct':i*10,'to_pct':(i+1)*10,'pairs':n})

    points = Counter()
    missing_position = 0
    for r in snoop:
        if r['vi_tri_trong_video_giay'] and r['ngay_hoc']:
            points[int(r['ngay_hoc']),int(float(r['vi_tri_trong_video_giay'])//60)] += 1
        else: missing_position += 1
    daily=[]
    for offset in range(14):
        d=(date.fromisoformat(LAUNCH)+timedelta(days=offset)).isoformat()
        daily.append({'date':d, 'openers':len({r['ma_hv'] for r in note_events if stamp(r).startswith(d) and r['su_kien']=='so_hieu_bai_opened'}),
                      'writers':len({r['ma_hv'] for r in writes if stamp(r).startswith(d)}),
                      'repeat_reviewers':len({r['ma_hv'] for r in note_events if stamp(r).startswith(d) and r['su_kien']=='so_hieu_bai_reviewed' and r['che_do']=='viet' and int(r['lan_nho_nhan_xet'] or 0)>=2})})
    groups=[]
    for group in sorted({r['nhom_lop'] for r in data['01']}):
        ids={u for u,r in learners.items() if r['nhom_lop']==group}
        groups.append({'group':group,'accounts':len(ids),'active':len(active(ids)), 'ever_active':len(active(ids,'2026-09-10')),
                       'video_events':sum(r['ma_hv'] in ids for r in data['04']), 'chat_messages':sum(r['ma_hv'] in ids for r in data['05'])})
    all_raw_snoop={r['ma_hv'] for r in data['05'] if r['agent_tra_loi']=='Trợ giảng Snoop'}
    all_ended={r['ma_hv'] for r in data['04'] if r['su_kien']=='video_ended'}
    all_opened={r['ma_hv'] for r in data['04'] if r['su_kien']=='video_opened'}
    hand=[]
    for p in random.Random(20261203).sample(sorted(valid),10):
        v=valid[p]; length=duration[p[1]]
        hand.append({'ma_hv':p[0], 'video':p[1], 'duration':length, 'event_rows':len(v['rows']),
                     'intervals':merged(v['segments'],length), 'covered_seconds':round(coverage(v['segments'],length),3),
                     'coverage_pct':round(100*coverage(v['segments'],length)/length,3),
                     'ended':v['ended'], 'complete':is_complete(v['segments'],length)})
    (ROOT/'work/2-video-check.json').write_text(json.dumps(hand,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    # Export only summaries to dashboard: no user IDs, messages, or notebook text.
    stats = {'window':{'start':START,'end':END,'notebook_start':LAUNCH}, 'accounts':len(learners), 'excluded':len(learners)-len(kept),
             'retained':len(kept), 'active':len(a), 'ever_active':len(active(kept,'2026-09-10')), 'never_active':len(kept-active(kept,'2026-09-10')),
             'groups':groups,'video':video_stats(kept),'ai':rate(len(ai_users),len(a)), 'ai_messages':len(snoop),
             'ai_all_agents':rate(len({r['ma_hv'] for r in chats}),len(a)), 'ai_exclude_buttons':rate(len(no_button),len(a)),
             'ai_button_messages':sum(button(r) for r in snoop), 'ai_missing_position':missing_position,
             'latency':{'p95_seconds':latency[math.ceil(.95*len(latency))-1], 'recorded':len(latency), 'missing':len(snoop)-len(latency)},
             'activation':rate(len(activated),len(eligible)), 'retention_w1':rate(ret_n,ret_d),
             'engagement':rate(sum(len(ds)>=2 for ds in person_weeks.values()),len(person_weeks)),
             'notebook':{'active_since_launch':len(after),'openers':len(openers),'writers':len(writers),'written_ideas':len(writes),
                         'adoption':rate(len(writers),len(after)), 'open_rate':rate(len(openers),len(after)),
                         'writer_among_openers':rate(len(writers&openers),len(openers)),
                         'writers_without_open':len(writers-openers), 'repeat_reviewers':len(re_reviewers),
                         'recall_people':len({r['ma_hv'] for r in entries if r['tra_loi_khi_on_tap'].strip()}),
                         'recall_ideas':sum(bool(r['tra_loi_khi_on_tap'].strip()) for r in entries),
                         'outcome_people':len(good_users), 'outcome_ideas':len(good), 'outcome_rate':rate(len(good_users),len(after)),
                         'outcome_weeks':ns_weeks,'labels':dict(Counter(l['label'] for l,r in zip(labels,data['07']) if r in writes))},
             'forks':{'unfiltered_active':len(active(set(learners))), 'unfiltered_video':video_stats(set(learners)),
                      'unfiltered_ai':rate(len({r['ma_hv'] for r in data['05'] if in_window(r) and r['agent_tra_loi']=='Trợ giảng Snoop'}),len(active(set(learners)))),
                      'no_unnamed_active':len(active(known)), 'no_unnamed_video':video_stats(known),
                      'full_period_active':len(active(kept,'2026-09-10')),
                      'app_only_active':len({r['ma_hv'] for r in data['02'] if r['ma_hv'] in kept and in_window(r) and r['su_kien']!='logged_out'}),
                      'chat_without_app':len({r['ma_hv'] for r in chats}- {r['ma_hv'] for r in data['02'] if r['ma_hv'] in kept and in_window(r) and r['su_kien']!='logged_out'}),
                      'session_twice':rate(sum(n>=2 for n in sessions.values()),len(sessions)),
                      'study_two_days':rate(sum(len(ds)>=2 for ds in days.values()),len(days)),
                      'study_people':len(days), 'one_day_multiple_sessions':sum(sessions[u]>=2 and len(ds)==1 for u,ds in days.items())},
             'before':compare('2026-11-03','2026-11-16'), 'after':compare('2026-11-17','2026-11-30'),
             'video_bins':bins, 'ai_points':[{'study_day':day,'minute':minute,'messages':n} for (day,minute),n in sorted(points.items())],
             'ai_by_hour':dict(sorted(Counter(int(stamp(r)[11:13]) for r in snoop).items())),
             'notebook_daily':daily,
             'hypothesis':{'writers_ai':rate(len(writers&ai_users),len(writers)),
                           'nonwriters_ai':rate(len((after-writers)&ai_users),len(after-writers))},
             'naive_ai_answer':{'ended_people_all_accounts':rate(len(all_ended),len(learners)),
                                'ended_people_openers':rate(len(all_ended&all_opened),len(all_opened)),
                                'snoop_people_all_accounts':rate(len(all_raw_snoop),len(learners))}}
    # Hypothesis must use the same post-launch period for both features.
    ai_after={r['ma_hv'] for r in snoop if in_window(r, LAUNCH)}
    stats['hypothesis']={'writers_ai':rate(len(writers&ai_after),len(writers)),
                         'nonwriters_ai':rate(len((after-writers)&ai_after),len(after-writers))}
    completed_users={p[0] for p,v in valid.items() if is_complete(v['segments'],duration[p[1]])}
    viewers={p[0] for p in valid}
    stats['hypothesis']['ai_video_completion']=rate(len(completed_users&ai_users),len(viewers&ai_users))
    stats['hypothesis']['nonai_video_completion']=rate(len(completed_users-ai_users),len(viewers-ai_users))
    stats['hypothesis']['repeat_review_outcome']=rate(len(re_reviewers&good_users),len(re_reviewers))
    stats['hypothesis']['other_writer_outcome']=rate(len((writers-re_reviewers)&good_users),len(writers-re_reviewers))
    stats['forks']['full_period_app_only']=len({r['ma_hv'] for r in data['02'] if r['ma_hv'] in kept and r['su_kien']!='logged_out'})
    assert len(kept)==2089 and len(learners)==2115
    assert all(r['ma_hv'] in learners for k in ['02','04','05','06','07','08'] for r in data[k])
    assert all(not v['segments'] or duration.get(p[1]) is None or coverage(v['segments'], duration[p[1]]) <= duration[p[1]] + 1e-8 for p,v in pairs.items())
    (HERE/'aggregates.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    template=(HERE/'template.html').read_text(encoding='utf-8')
    (HERE/'dashboard.html').write_text(template.replace('__AGGREGATES__',json.dumps(stats,ensure_ascii=False).replace('</','<\\/')),encoding='utf-8')
    print(json.dumps({k:v for k,v in stats.items() if k not in {'ai_points','notebook_daily','video_bins','ai_by_hour'}},ensure_ascii=False,indent=2))


if __name__=='__main__':
    build()

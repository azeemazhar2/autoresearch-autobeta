#!/usr/bin/env python3
"""Auto-beta iteration runner for EV growth strategy."""
import json, subprocess, sys, os, time

WORK_DIR = os.path.expanduser("~/clawd/ev-growth-autobeta")
SONNET = "us.anthropic.claude-sonnet-4-6"
OPUS = "us.anthropic.claude-opus-4-6-v1"

def call_bedrock(model_id, prompt, max_tokens=8192):
    """Call Bedrock invoke-model and return response text."""
    prompt_clean = prompt.encode('ascii', 'replace').decode('ascii')
    payload = {
        'anthropic_version': 'bedrock-2023-05-31',
        'max_tokens': max_tokens,
        'messages': [{'role': 'user', 'content': prompt_clean}]
    }
    payload_path = '/tmp/bedrock_iter_payload.json'
    response_path = '/tmp/bedrock_iter_response.json'
    with open(payload_path, 'w') as f:
        json.dump(payload, f)
    
    for attempt in range(3):
        result = subprocess.run([
            'aws', 'bedrock-runtime', 'invoke-model',
            '--model-id', model_id,
            '--region', 'us-east-1',
            '--body', f'fileb://{payload_path}',
            '--content-type', 'application/json',
            '--accept', 'application/json',
            '--cli-read-timeout', '600',
            response_path
        ], capture_output=True, text=True, timeout=600)
        
        if result.returncode == 0:
            with open(response_path) as f:
                data = json.load(f)
            return data['content'][0]['text']
        
        print(f"  Bedrock attempt {attempt+1} failed: {result.stderr[:200]}", file=sys.stderr)
        if attempt < 2:
            time.sleep(30 * (attempt + 1))
    
    raise Exception(f"Bedrock call failed after 3 attempts")

def read_file(name):
    with open(os.path.join(WORK_DIR, name)) as f:
        return f.read()

def write_file(name, content):
    with open(os.path.join(WORK_DIR, name), 'w') as f:
        f.write(content)

def extract_score(eval_text):
    """Extract FINAL SCORE from evaluation text."""
    for line in eval_text.split('\n'):
        if 'FINAL SCORE:' in line:
            try:
                return float(line.split('FINAL SCORE:')[1].strip().split()[0])
            except:
                pass
    return 0.0

def extract_direction(eval_text):
    """Extract SUGGESTED DIRECTION from evaluation text."""
    for line in eval_text.split('\n'):
        if 'SUGGESTED DIRECTION:' in line:
            return line.split('SUGGESTED DIRECTION:')[1].strip()
    return ""

def run_iteration(thread_num, thread_axis, version_num, current_best_file, best_score, feedback):
    """Run one iteration: generate with sonnet, evaluate with opus."""
    program = read_file('program.md')
    current_best = read_file(current_best_file)
    evaluate = read_file('evaluate.md')
    
    # Generate
    gen_prompt = f"""You are an expert newsletter growth strategist iterating on a paid subscriber growth strategy for Exponential View.

PROBLEM STATEMENT:
{program}

CURRENT BEST (score: {best_score}/10):
{current_best}

EVALUATOR FEEDBACK:
{feedback}

YOUR THREAD FOCUS: {thread_axis}

TASK: Generate a significantly improved version. Make ONE major structural change focused on your thread axis. Address the evaluator's specific feedback. Every tactic must be implementable with Substack's actual native tools (no phantom features).

Structural signature (pick one per dimension):
- Dim 1 - Primary Growth Lever: [editorial-quality | platform-mechanics | community-bridging | conversion-optimization | partnership-network | product-bundling]
- Dim 2 - Azeem's Role: [writer-focused | community-leader | strategist-delegator | brand-ambassador]
- Dim 3 - Revenue Model: [paywall-optimization | annual-bundling | tiered-access | community-premium | event-hybrid]

Output the FULL revised strategy plus your structural signature at the top as: SIGNATURE: [dim1, dim2, dim3]"""

    print(f"\n  Generating v{version_num} (Thread {thread_num}: {thread_axis[:40]}...)...")
    new_version = call_bedrock(SONNET, gen_prompt)
    
    # Save
    write_file(f'experiment_v{version_num}.md', new_version)
    print(f"  Saved experiment_v{version_num}.md")
    
    # Evaluate
    eval_prompt = f"""{evaluate}

---
STRATEGY TO EVALUATE:

{new_version}

---
Previous best score: {best_score}. Now evaluate the strategy above using the exact scoring protocol. Be rigorous. Use the full 1-10 range."""

    print(f"  Evaluating v{version_num} with opus...")
    eval_result = call_bedrock(OPUS, eval_prompt, max_tokens=4096)
    
    score = extract_score(eval_result)
    direction = extract_direction(eval_result)
    
    # Extract signature
    sig = "unknown"
    for line in new_version.split('\n')[:5]:
        if 'SIGNATURE:' in line:
            sig = line.split('SIGNATURE:')[1].strip()
            break
    
    print(f"  v{version_num}: score={score}, prev_best={best_score}, verdict={'KEEP' if score >= best_score else 'DISCARD'}")
    
    return {
        'version': version_num,
        'score': score,
        'direction': direction,
        'signature': sig,
        'eval_text': eval_result,
        'kept': score >= best_score
    }

def main():
    # Thread state
    threads = [
        {'num': 1, 'axis': 'Growth Model / Acquisition Channels - WHERE do new paid subscribers come from?', 'best_file': 'experiment_v1.md', 'best_score': 6.78, 'discards': 0},
        {'num': 2, 'axis': 'Conversion Architecture / Paywall Strategy - HOW do free become paid? Use ONLY Substack native tools.', 'best_file': 'experiment_v1.md', 'best_score': 6.78, 'discards': 0},
        {'num': 3, 'axis': 'Community Bridging / Network Effects - WHO do we reach and how do bridges compound?', 'best_file': 'experiment_v1.md', 'best_score': 6.78, 'discards': 0},
    ]
    
    global_best_score = 6.78
    global_best_file = 'experiment_v1.md'
    version_counter = 2
    log_entries = []
    consecutive_global_fails = 0
    
    # Start feedback from v1 evaluation
    feedback = "Platform-capability mismatch: the strategy assumes tools Substack doesn't have (behavioral email sequences, A/B pricing, scroll analytics). Audit every tactic against Substack's actual feature set. Use only native tools or specify exact external tool + cost. Add Substack Boost and audio/podcast features. Cut community bridges to 4 (every 6 weeks). Build in off-weeks for sustainability."
    
    total_iterations = 0
    max_iterations = 28  # 28 more to reach ~30 total
    
    for round_num in range(max_iterations):
        thread_idx = round_num % 3
        thread = threads[thread_idx]
        
        print(f"\n{'='*60}")
        print(f"Iteration {round_num+1}/{max_iterations} | Thread {thread['num']} | v{version_counter}")
        print(f"Thread axis: {thread['axis'][:60]}...")
        print(f"Thread best: {thread['best_score']:.2f} | Global best: {global_best_score:.2f}")
        
        result = run_iteration(
            thread['num'], thread['axis'], version_counter,
            thread['best_file'], thread['best_score'], feedback
        )
        
        log_entry = f"| {round_num+1} | T{thread['num']} | v{result['version']} | {result['score']:.2f} | {result['score'] - thread['best_score']:+.2f} | {'KEEP' if result['kept'] else 'DISCARD'} | {result['signature'][:50]} | {result['direction'][:60]} |"
        log_entries.append(log_entry)
        
        if result['kept']:
            thread['best_file'] = f"experiment_v{version_counter}.md"
            thread['best_score'] = result['score']
            thread['discards'] = 0
            consecutive_global_fails = 0
            feedback = result['direction']
            
            if result['score'] > global_best_score:
                global_best_score = result['score']
                global_best_file = f"experiment_v{version_counter}.md"
                print(f"  *** NEW GLOBAL BEST: {global_best_score:.2f} ***")
        else:
            thread['discards'] += 1
            consecutive_global_fails += 1
            feedback = f"DISCARDED (score {result['score']:.2f} < {thread['best_score']:.2f}). Direction hint: {result['direction']}"
        
        version_counter += 1
        total_iterations += 1
        
        # Tournament at iteration 15
        if total_iterations == 14:
            print(f"\n{'='*60}")
            print("TOURNAMENT at iteration 15")
            scores = [(t['num'], t['best_score'], t['best_file']) for t in threads]
            scores.sort(key=lambda x: x[1], reverse=True)
            print(f"  T{scores[0][0]}: {scores[0][1]:.2f} | T{scores[1][0]}: {scores[1][1]:.2f} | T{scores[2][0]}: {scores[2][1]:.2f}")
            # Retire lowest, reinit from global best
            lowest = scores[2]
            for t in threads:
                if t['num'] == lowest[0]:
                    t['best_file'] = global_best_file
                    t['best_score'] = global_best_score
                    t['discards'] = 0
                    print(f"  Retired T{t['num']}, reinit from global best ({global_best_score:.2f})")
        
        # Convergence check
        if consecutive_global_fails >= 10:
            print(f"\n10 consecutive non-improvements. CONVERGING.")
            break
        
        # Brief pause to avoid rate limits
        time.sleep(2)
    
    # Write final log
    print(f"\n{'='*60}")
    print(f"RUN COMPLETE. Global best: {global_best_score:.2f} ({global_best_file})")
    print(f"Total iterations: {total_iterations + 2}")  # +2 for v0 eval + v1
    
    # Append to run-log
    with open(os.path.join(WORK_DIR, 'run-log.md'), 'a') as f:
        for entry in log_entries:
            f.write(entry + '\n')
        f.write(f"\n## Final Results\n")
        f.write(f"- **Global Best:** {global_best_file} (score: {global_best_score:.2f})\n")
        f.write(f"- **Total Iterations:** {total_iterations + 2}\n")
        for t in threads:
            f.write(f"- Thread {t['num']}: {t['best_score']:.2f} ({t['best_file']})\n")
    
    print(f"GLOBAL_BEST_FILE={global_best_file}")
    print(f"GLOBAL_BEST_SCORE={global_best_score}")

if __name__ == '__main__':
    main()

import time
import random
import sys

def run_gugudan_challenge():
    print("=" * 55)
    print("        ⚡ [1분 구구단/구구셈 스피드 챌린지] ⚡")
    print("=" * 55)
    print(" 60초 동안 무작위 구구단 문제를 최대한 많이 풀어보세요!")
    print(" ※ 정답을 입력하고 [Enter]를 누르면 됩니다.")
    print("=" * 55)
    
    input("\n▶ 시작하려면 [Enter] 키를 누르세요...")
    
    print("\n3초 후 시작합니다!")
    for i in range(3, 0, -1):
        print(f"[{i}]...")
        time.sleep(1)
    
    print("\n🚀 START! 1분 챌린지 시작!\n")
    
    start_time = time.time()
    time_limit = 60 # 60초
    
    score = 0
    total_attempts = 0
    combo = 0
    max_combo = 0
    wrong_list = []
    
    last_n1, last_n2 = 0, 0
    
    while True:
        elapsed = time.time() - start_time
        remaining = int(time_limit - elapsed)
        
        if remaining <= 0:
            print("\n⏰ 삐익---! 1분이 종료되었습니다!\n")
            break
            
        # 2단 ~ 9단 무작위 출제 (연속 중복 방지)
        while True:
            n1 = random.randint(2, 9)
            n2 = random.randint(2, 9)
            if (n1, n2) != (last_n1, last_n2):
                break
        last_n1, last_n2 = n1, n2
        correct_answer = n1 * n2
        
        # 질문 출력 (남은 시간 표시)
        prompt = f"[남은시간: {remaining:02d}초 | 점수: {score}개] {n1} × {n2} = "
        
        try:
            user_input = input(prompt).strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\n챌린지가 중단되었습니다.")
            return

        # 입력 시점에 이미 시간이 초과되었는지 확인
        if time.time() - start_time >= time_limit:
            print("\n⏰ 시간 종료 후에 입력되었습니다!")
            break
            
        total_attempts += 1
        
        if user_input.isdigit() and int(user_input) == correct_answer:
            score += 1
            combo += 1
            if combo > max_combo:
                max_combo = combo
            combo_msg = f" (🔥 {combo} 콤보!)" if combo >= 3 else ""
            print(f"   -> ⭕ 정답!{combo_msg}\n")
        else:
            combo = 0
            ans_str = user_input if user_input else "(미입력)"
            print(f"   -> ❌ 오답! 정답은 [{correct_answer}] 입니다.\n")
            wrong_list.append((n1, n2, ans_str, correct_answer))
            
    # 결과 화면 출력
    print("=" * 55)
    print("                 📊 챌린지 최종 결과")
    print("=" * 55)
    
    accuracy = (score / total_attempts * 100) if total_attempts > 0 else 0
    
    # 칭호 결정
    if score >= 45:
        title = "⚡ 빛의 속도! 암산의 신"
    elif score >= 35:
        title = "👑 구구단 대마왕"
    elif score >= 25:
        title = "🏆 구구단 마스터"
    elif score >= 18:
        title = "🥈 숙련된 계산러"
    elif score >= 10:
        title = "🥉 구구단 도전자"
    else:
        title = "🌱 구구단 새싹"
        
    print(f"  🏆 등급 / 칭호      : {title}")
    print(f"  ✅ 맞힌 개수        : {score}개")
    print(f"  ⚡ 분당 속도 (PPM)  : {score} 개/분")
    print(f"  🎯 정답률           : {accuracy:.1f}% ({score}/{total_attempts})")
    print(f"  🔥 최대 콤보        : {max_combo}회")
    print("-" * 55)
    
    if wrong_list:
        print("  ❌ [오답 노트]")
        for w in wrong_list:
            print(f"    - {w[0]} × {w[1]} = 입력: {w[2]} (정답: {w[3]})")
    else:
        print("  🎉 모든 문제를 완벽하게 맞혔습니다 (오답 없음)!")
        
    print("=" * 55)
    print("수고하셨습니다!\n")

if __name__ == "__main__":
    while True:
        run_gugudan_challenge()
        retry = input("다시 도전하시겠습니까? (y/n): ").strip().lower()
        if retry != 'y':
            print("프로그램을 종료합니다. 감사합니다!")
            break

import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import random

# 페이지 설정
st.set_page_config(page_title="캐릭터 수학 게임", layout="wide")

# 캐릭터 스타일 생성 함수 (시드 기반으로 일관된 스타일 유지)
def get_character_style(seed):
    random.seed(seed)
    styles = {
        'body_shape': random.choice(['ellipse', 'circle', 'polygon']),  # 몸통 모양
        'body_color': random.choice(['#90EE90', '#FF6B9D', '#FFD700', '#87CEEB', '#FFA500', '#98D8C8']),
        'face_shape': random.choice(['circle', 'square', 'triangle']),  # 얼굴 모양
        'face_color': random.choice(['#FFB84D', '#FF69B4', '#87CEEB', '#FFD700', '#FF6B6B', '#9B59B6']),
        'eye_style': random.choice(['round', 'oval']),  # 눈 스타일
        'eye_color': random.choice(['#333333', '#2E86C1', '#8E44AD', '#117A65', '#D35400']),
        'hair_style': random.choice(['spiky', 'curly', 'wavy', 'zigzag']),  # 머리카락 스타일
        'hair_color': random.choice(['#333333', '#8B4513', '#FF1493', '#4169E1', '#FF8C00']),
    }
    return styles

# 캐릭터 그리기 함수
def draw_character(body, limbs, face, eyes, hair, character_style=None):
    fig, ax = plt.subplots(1, 1, figsize=(6, 8))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 12)
    ax.axis('off')
    
    # 배경색
    fig.patch.set_facecolor('#E8F4F8')
    ax.set_facecolor('#E8F4F8')
    
    if character_style is None:
        character_style = get_character_style(0)
    
    # 몸통 그리기
    if body:
        body_color = character_style['body_color']
        body_shape = character_style['body_shape']
        
        if body_shape == 'ellipse':
            body_ellipse = patches.Ellipse((5, 7), 2.5, 3, linewidth=2.5, edgecolor='#333', facecolor=body_color)
            ax.add_patch(body_ellipse)
        elif body_shape == 'circle':
            body_circle = patches.Circle((5, 7), 1.6, linewidth=2.5, edgecolor='#333', facecolor=body_color)
            ax.add_patch(body_circle)
        elif body_shape == 'polygon':  # 육각형
            polygon = patches.RegularPolygon((5, 7), 6, radius=1.5, linewidth=2.5, edgecolor='#333', facecolor=body_color)
            ax.add_patch(polygon)
        
        # 몸통에 반점/패턴 추가
        ax.plot(4.5, 7.2, 'o', color='white', markersize=8, alpha=0.7)
        ax.plot(5.5, 6.8, 'o', color='white', markersize=6, alpha=0.7)
        ax.plot(5, 7.5, 'o', color='white', markersize=5, alpha=0.7)
    
    # 팔다리 그리기 (몸통과 함께)
    if body and limbs:
        arm_color = '#333'
        hand_color = character_style['body_color']
        leg_color = '#333'
        foot_color = character_style['body_color']
        
        # 더 굵고 자유로운 팔
        left_arm_x = [3.3, 2.8, 2.4, 2.1]
        left_arm_y = [7.6, 8.1, 8.4, 8.2]
        right_arm_x = [6.7, 7.2, 7.6, 7.9]
        right_arm_y = [7.6, 8.1, 8.4, 8.2]
        ax.plot(left_arm_x, left_arm_y, color=arm_color, linewidth=8, solid_capstyle='round')
        ax.plot(right_arm_x, right_arm_y, color=arm_color, linewidth=8, solid_capstyle='round')
        ax.plot([2.1, 1.9, 2.0], [8.2, 8.4, 8.7], color=arm_color, linewidth=8, solid_capstyle='round')
        ax.plot([7.9, 8.1, 8.0], [8.2, 8.4, 8.7], color=arm_color, linewidth=8, solid_capstyle='round')
        ax.plot(1.95, 8.8, 'o', color=hand_color, markersize=20, markeredgecolor='#222', markeredgewidth=2)
        ax.plot(8.05, 8.8, 'o', color=hand_color, markersize=20, markeredgecolor='#222', markeredgewidth=2)
        ax.plot([1.95, 1.7], [8.8, 9.0], 'k-', linewidth=4)
        ax.plot([1.95, 2.15], [8.8, 9.0], 'k-', linewidth=4)
        ax.plot([8.05, 7.8], [8.8, 9.0], 'k-', linewidth=4)
        ax.plot([8.05, 8.3], [8.8, 9.0], 'k-', linewidth=4)
        
        # 더 굵고 유연한 다리
        left_leg_x = [4.2, 4.0, 3.7, 3.4]
        left_leg_y = [5.2, 4.7, 4.4, 4.0]
        right_leg_x = [5.8, 6.0, 6.3, 6.6]
        right_leg_y = [5.2, 4.7, 4.4, 4.0]
        ax.plot(left_leg_x, left_leg_y, color=leg_color, linewidth=8, solid_capstyle='round')
        ax.plot(right_leg_x, right_leg_y, color=leg_color, linewidth=8, solid_capstyle='round')
        ax.plot(3.4, 4.0, 'o', color=foot_color, markersize=18, markeredgecolor='#222', markeredgewidth=2)
        ax.plot(6.6, 4.0, 'o', color=foot_color, markersize=18, markeredgecolor='#222', markeredgewidth=2)
        ax.plot([3.4, 3.2], [4.0, 4.3], 'k-', linewidth=4)
        ax.plot([3.4, 3.6], [4.0, 4.3], 'k-', linewidth=4)
        ax.plot([6.6, 6.4], [4.0, 4.3], 'k-', linewidth=4)
        ax.plot([6.6, 6.8], [4.0, 4.3], 'k-', linewidth=4)
    
    # 얼굴 그리기
    if face:
        face_color = character_style['face_color']
        face_shape = character_style['face_shape']
        
        if face_shape == 'circle':
            face_obj = patches.Circle((5, 9.2), 1.4, linewidth=2.5, edgecolor='#333', facecolor=face_color)
            ax.add_patch(face_obj)
        elif face_shape == 'square':
            face_obj = patches.Rectangle((3.6, 7.8), 2.8, 2.8, linewidth=2.5, edgecolor='#333', facecolor=face_color)
            ax.add_patch(face_obj)
        elif face_shape == 'triangle':
            triangle = np.array([[5, 10.6], [3.6, 7.8], [6.4, 7.8]])
            face_obj = patches.Polygon(triangle, linewidth=2.5, edgecolor='#333', facecolor=face_color)
            ax.add_patch(face_obj)
        
        # 얼굴에 반점
        ax.plot(4.2, 9.8, 'o', color='white', markersize=6, alpha=0.7)
        ax.plot(5.8, 9.8, 'o', color='white', markersize=6, alpha=0.7)
    
    # 눈 그리기
    if eyes and face:
        eye_style = character_style['eye_style']
        eye_color = character_style['eye_color']
        
        if eye_style == 'round':
            # 동그란 눈
            left_eye = patches.Circle((4.2, 9.5), 0.35, linewidth=1.5, edgecolor='#333', facecolor='white')
            ax.add_patch(left_eye)
            ax.plot(4.2, 9.5, 'o', color=eye_color, markersize=16)
            ax.plot(4.35, 9.65, 'o', color='white', markersize=5)
            
            right_eye = patches.Circle((5.8, 9.5), 0.35, linewidth=1.5, edgecolor='#333', facecolor='white')
            ax.add_patch(right_eye)
            ax.plot(5.8, 9.5, 'o', color=eye_color, markersize=16)
            ax.plot(5.95, 9.65, 'o', color='white', markersize=5)
        
        elif eye_style == 'star' or eye_style == 'oval':
            # 사람 눈처럼 둥근 흰자와 동공
            left_eye = patches.Ellipse((4.2, 9.5), 0.65, 0.38, linewidth=1.5, edgecolor='#333', facecolor='white')
            ax.add_patch(left_eye)
            ax.plot(4.2, 9.5, 'o', color=eye_color, markersize=12)
            ax.plot(4.35, 9.65, 'o', color='white', markersize=5)
            ax.plot([3.9, 4.5], [9.7, 9.7], color='#333', linewidth=1.8)

            right_eye = patches.Ellipse((5.8, 9.5), 0.65, 0.38, linewidth=1.5, edgecolor='#333', facecolor='white')
            ax.add_patch(right_eye)
            ax.plot(5.8, 9.5, 'o', color=eye_color, markersize=12)
            ax.plot(5.95, 9.65, 'o', color='white', markersize=5)
            ax.plot([5.4, 6.0], [9.7, 9.7], color='#333', linewidth=1.8)
            
            right_eye = patches.Ellipse((5.8, 9.5), 0.5, 0.3, linewidth=1.5, edgecolor='#333', facecolor='white')
            ax.add_patch(right_eye)
            ax.plot(5.8, 9.5, 'o', color=eye_color, markersize=12)
        
        elif eye_style == 'x':
            # X 모양 눈
            ax.plot([4, 4.4], [9.3, 9.7], 'k-', linewidth=2.5)
            ax.plot([4.4, 4], [9.3, 9.7], 'k-', linewidth=2.5)
            ax.plot([5.6, 6], [9.3, 9.7], 'k-', linewidth=2.5)
            ax.plot([6, 5.6], [9.3, 9.7], 'k-', linewidth=2.5)
        
        # 입 그리기
        mouth = patches.Arc((5, 8.65), 1.1, 0.7, theta1=200, theta2=340, linewidth=3, color='#333')
        ax.add_patch(mouth)
        ax.plot([4.3, 4.6], [8.55, 8.45], 'k-', linewidth=2)
        ax.plot([4.7, 5.0], [8.55, 8.45], 'k-', linewidth=2)
        ax.plot([5.1, 5.4], [8.55, 8.45], 'k-', linewidth=2)
    
    # 머리카락 그리기
    if hair and face:
        hair_style = character_style['hair_style']
        hair_color = character_style['hair_color']
        base_x = 5
        base_y = 10.7
        
        if hair_style == 'spiky':
            # 머리카락 같은 뾰족한 갈기
            for i in range(9):
                x_root = 3.2 + i * 0.45
                y_root = base_y - 0.1 * abs(i - 4)
                x_tip = x_root + random.uniform(-0.2, 0.2)
                y_tip = y_root + random.uniform(0.9, 1.4)
                ax.plot([x_root, x_tip], [y_root, y_tip], color=hair_color, linewidth=5, solid_capstyle='round')
                ax.plot([x_root + random.uniform(-0.1, 0.1), x_tip + random.uniform(-0.15, 0.15)], [y_root + 0.1, y_tip + random.uniform(0.1, 0.3)], color=hair_color, linewidth=3, alpha=0.85)
            for x in np.linspace(3.3, 6.7, 5):
                ax.plot(x, base_y, 'o', color=hair_color, markersize=7)
        
        elif hair_style == 'curly':
            # 부드러운 곱슬머리
            for i in range(4):
                x_center = base_x + (i - 1.5) * 0.8
                y_center = base_y - 0.1 * abs(i - 1.5)
                theta = np.linspace(0, 2 * np.pi, 80)
                hair_x = x_center + 0.35 * np.cos(theta) + 0.15 * np.sin(3 * theta)
                hair_y = y_center + 0.35 * np.sin(theta) + 0.15 * np.cos(3 * theta)
                ax.plot(hair_x, hair_y, color=hair_color, linewidth=4)
            for x in np.linspace(3.25, 6.75, 7):
                ax.plot([x, x + random.uniform(-0.15, 0.15)], [base_y - 0.1, base_y - 0.7], color=hair_color, linewidth=3, alpha=0.9)
        
        elif hair_style == 'wavy':
            # 물결 머리카락
            for i in range(5):
                start_x = 3.2 + i * 0.55
                y_offset = base_y - 0.15 * i
                wave_x = np.linspace(start_x, start_x + 0.7, 70)
                wave_y = y_offset + 0.25 * np.sin((wave_x - start_x) * 4 + i * 0.9)
                ax.plot(wave_x, wave_y, color=hair_color, linewidth=5, alpha=0.95, solid_capstyle='round')
                ax.plot(wave_x, wave_y - 0.3, color=hair_color, linewidth=2, alpha=0.6)
        
        elif hair_style == 'zigzag':
            # 지그재그 컬
            for i in range(7):
                x_root = 3.1 + i * 0.55
                y_root = base_y - 0.15 * ((i % 2) * 2 - 1)
                zig_x = [x_root, x_root + 0.18, x_root + 0.33, x_root + 0.5, x_root + 0.7]
                zig_y = [y_root, y_root + 0.55, y_root + 0.2, y_root + 0.9, y_root + 0.35]
                ax.plot(zig_x, zig_y, color=hair_color, linewidth=4)
                ax.plot([zig_x[-1], zig_x[-1] + 0.05], [zig_y[-1], zig_y[-1] + 0.35], color=hair_color, linewidth=2)
            ax.plot([3.0, 7.0], [base_y - 0.15, base_y - 0.15], color=hair_color, linewidth=8, alpha=0.3)
    
    return fig

# 문제 생성 함수
def generate_question(operation):
    if operation == 'addition':
        a = random.randint(12, 68)
        b = random.randint(8, 39)
        question = f"{a} + {b} = ?"
        answer = a + b
    elif operation == 'subtraction':
        a = random.randint(25, 82)
        b = random.randint(7, min(49, a - 5))
        question = f"{a} - {b} = ?"
        answer = a - b
    elif operation == 'multiplication':
        if random.random() < 0.5:
            a = random.randint(100, 999)
            b = random.randint(2, 9)
        else:
            a = random.randint(12, 99)
            b = random.randint(12, 99)
        question = f"{a} × {b} = ?"
        answer = a * b
    elif operation == 'division':
        b = random.randint(2, 9)
        answer = random.randint(12, 99)
        a = b * answer
        question = f"{a} ÷ {b} = ?"
    
    return question, answer

# 세션 상태 초기화
if 'stage' not in st.session_state:
    st.session_state.stage = 'intro'
    st.session_state.body = False
    st.session_state.limbs = False
    st.session_state.face = False
    st.session_state.eyes = False
    st.session_state.hair = False
    st.session_state.current_question = None
    st.session_state.answered_correctly = None
    st.session_state.character_style = None

# 캐릭터 스타일 한 번만 생성
if st.session_state.character_style is None:
    st.session_state.character_style = get_character_style(random.randint(0, 10000))

# 인트로 화면
if st.session_state.stage == 'intro':
    st.markdown("<h1 style='text-align: center; color: #FF69B4;'>🎨 내 캐릭터 만들기!</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align: center; color: #333;'>자신만의 고유한 캐릭터를 만들러 가볼까요?</h3>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-size: 18px; color: #666;'>수학 문제를 풀어서 캐릭터를 완성해보세요!</p>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button('🚀 시작하기', key='start_button', use_container_width=True):
            st.session_state.stage = 'addition'
            st.session_state.current_question = generate_question('addition')
            st.rerun()

# 덧셈 단계
elif st.session_state.stage == 'addition':
    st.markdown("<h2 style='color: #FF6B6B;'>덧셈 문제 - 몸통과 팔다리 그리기 🟢</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        fig = draw_character(st.session_state.body, st.session_state.limbs, False, False, False, st.session_state.character_style)
        st.pyplot(fig)
    
    with col2:
        st.markdown("### 📝 문제를 풀어보세요!")
        if st.session_state.current_question is None:
            st.session_state.current_question = generate_question('addition')
        
        question, correct_answer = st.session_state.current_question
        st.markdown(f"### {question}", unsafe_allow_html=True)
        
        user_input = st.number_input("답을 입력하세요:", value=None, placeholder="숫자를 입력하세요", key='addition_input')
        
        if st.button('✅ 제출하기', key='check_addition'):
            if user_input is not None:
                if user_input == correct_answer:
                    st.session_state.answered_correctly = True
                    st.session_state.body = True
                    st.session_state.limbs = True
                    st.rerun()
                else:
                    st.session_state.answered_correctly = False
                    st.rerun()
        
        if st.session_state.answered_correctly == True:
            st.markdown("<p style='color: green; font-size: 20px; font-weight: bold;'>✅ 정답!</p>", unsafe_allow_html=True)
            if st.button('➡️ 다음 문제로', key='next_to_subtraction'):
                st.session_state.stage = 'subtraction'
                st.session_state.current_question = generate_question('subtraction')
                st.session_state.answered_correctly = None
                st.rerun()
        elif st.session_state.answered_correctly == False:
            st.markdown("<p style='color: red; font-size: 20px; font-weight: bold;'>❌ 다시 도전해봅시다!</p>", unsafe_allow_html=True)

# 뺄셈 단계
elif st.session_state.stage == 'subtraction':
    st.markdown("<h2 style='color: #4ECDC4;'>뺄셈 문제 - 얼굴 그리기 🟠</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        fig = draw_character(st.session_state.body, st.session_state.limbs, st.session_state.face, False, False, st.session_state.character_style)
        st.pyplot(fig)
    
    with col2:
        st.markdown("### 📝 문제를 풀어보세요!")
        if st.session_state.current_question is None:
            st.session_state.current_question = generate_question('subtraction')
        
        question, correct_answer = st.session_state.current_question
        st.markdown(f"### {question}", unsafe_allow_html=True)
        
        user_input = st.number_input("답을 입력하세요:", value=None, placeholder="숫자를 입력하세요", key='subtraction_input')
        
        if st.button('✅ 제출하기', key='check_subtraction'):
            if user_input is not None:
                if user_input == correct_answer:
                    st.session_state.answered_correctly = True
                    st.session_state.face = True
                    st.rerun()
                else:
                    st.session_state.answered_correctly = False
                    st.rerun()
        
        if st.session_state.answered_correctly == True:
            st.markdown("<p style='color: green; font-size: 20px; font-weight: bold;'>✅ 정답!</p>", unsafe_allow_html=True)
            if st.button('➡️ 다음 문제로', key='next_to_multiplication'):
                st.session_state.stage = 'multiplication'
                st.session_state.current_question = generate_question('multiplication')
                st.session_state.answered_correctly = None
                st.rerun()
        elif st.session_state.answered_correctly == False:
            st.markdown("<p style='color: red; font-size: 20px; font-weight: bold;'>❌ 다시 도전해봅시다!</p>", unsafe_allow_html=True)

# 곱셈 단계
elif st.session_state.stage == 'multiplication':
    st.markdown("<h2 style='color: #FFE66D;'>곱셈 문제 - 눈 그리기 👀</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        fig = draw_character(st.session_state.body, st.session_state.limbs, st.session_state.face, st.session_state.eyes, False, st.session_state.character_style)
        st.pyplot(fig)
    
    with col2:
        st.markdown("### 📝 문제를 풀어보세요!")
        if st.session_state.current_question is None:
            st.session_state.current_question = generate_question('multiplication')
        
        question, correct_answer = st.session_state.current_question
        st.markdown(f"### {question}", unsafe_allow_html=True)
        
        user_input = st.number_input("답을 입력하세요:", value=None, placeholder="숫자를 입력하세요", key='multiplication_input')
        
        if st.button('✅ 제출하기', key='check_multiplication'):
            if user_input is not None:
                if user_input == correct_answer:
                    st.session_state.answered_correctly = True
                    st.session_state.eyes = True
                    st.rerun()
                else:
                    st.session_state.answered_correctly = False
                    st.rerun()
        
        if st.session_state.answered_correctly == True:
            st.markdown("<p style='color: green; font-size: 20px; font-weight: bold;'>✅ 정답!</p>", unsafe_allow_html=True)
            if st.button('➡️ 다음 문제로', key='next_to_division'):
                st.session_state.stage = 'division'
                st.session_state.current_question = generate_question('division')
                st.session_state.answered_correctly = None
                st.rerun()
        elif st.session_state.answered_correctly == False:
            st.markdown("<p style='color: red; font-size: 20px; font-weight: bold;'>❌ 다시 도전해봅시다!</p>", unsafe_allow_html=True)

# 나눗셈 단계
elif st.session_state.stage == 'division':
    st.markdown("<h2 style='color: #95E1D3;'>나눗셈 문제 - 머리카락 그리기 ✨</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        fig = draw_character(st.session_state.body, st.session_state.limbs, st.session_state.face, st.session_state.eyes, st.session_state.hair, st.session_state.character_style)
        st.pyplot(fig)
    
    with col2:
        st.markdown("### 📝 문제를 풀어보세요!")
        if st.session_state.current_question is None:
            st.session_state.current_question = generate_question('division')
        
        question, correct_answer = st.session_state.current_question
        st.markdown(f"### {question}", unsafe_allow_html=True)
        
        user_input = st.number_input("답을 입력하세요:", value=None, placeholder="숫자를 입력하세요", key='division_input')
        
        if st.button('✅ 제출하기', key='check_division'):
            if user_input is not None:
                if user_input == correct_answer:
                    st.session_state.answered_correctly = True
                    st.session_state.hair = True
                    st.rerun()
                else:
                    st.session_state.answered_correctly = False
                    st.rerun()
        
        if st.session_state.answered_correctly == True:
            st.markdown("<p style='color: green; font-size: 20px; font-weight: bold;'>✅ 정답!</p>", unsafe_allow_html=True)
            if st.button('🎉 완성된 캐릭터 보기', key='view_complete'):
                st.session_state.stage = 'complete'
                st.rerun()
        elif st.session_state.answered_correctly == False:
            st.markdown("<p style='color: red; font-size: 20px; font-weight: bold;'>❌ 다시 도전해봅시다!</p>", unsafe_allow_html=True)

# 완성 단계
elif st.session_state.stage == 'complete':
    st.markdown("<h1 style='text-align: center; color: #FF69B4;'>🎉 축하합니다!</h1>", unsafe_allow_html=True)
    st.markdown("<h2 style='text-align: center; color: #FFD700;'>캐릭터를 완성했어요!</h2>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        fig = draw_character(True, True, True, True, True, st.session_state.character_style)
        st.pyplot(fig)
    
    st.markdown("<p style='text-align: center; font-size: 20px; color: #333;'>아주 잘했어요! 🌟</p>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button('🔄 다시 시작하기', use_container_width=True):
            st.session_state.stage = 'intro'
            st.session_state.body = False
            st.session_state.limbs = False
            st.session_state.face = False
            st.session_state.eyes = False
            st.session_state.hair = False
            st.session_state.current_question = None
            st.session_state.answered_correctly = None
            st.session_state.character_style = get_character_style(random.randint(0, 10000))
            st.rerun()

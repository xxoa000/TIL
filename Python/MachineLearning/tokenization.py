from transformers import AutoTokenizer

# 사용할 모델을 입력. (phi-4: 마이크로소프트사가 만든 경량화 모델, 한글을 잘 지원함.)
model_id = "microsoft/phi-4"
# 해당 모델의 토크나이저를 자동으로 내려받음.
tokenizer = AutoTokenizer.from_pretrained(model_id)



""" 1. 토큰화로 문장 쪼개기. """

text = "I am studying tokenization."
tokens = tokenizer.tokenize(text)
print(tokens)
# 출력결과 ['I', 'Ġam', 'Ġstudying', 'Ġtoken', 'ization', '.']
# Ġ: 특수토큰, 문자 앞에 공백이 있었다는 의미.
# tokenization(토큰화) -> token(토큰) / ization(화) 로 쪼개져서 저장됨.



""" 2. 토큰화된 문장을 숫자로 바꾸기.
    이 과정을 '토큰 ID 변환 (toekn ID mapping)' 이라고 한다.
    각 토큰은 사용하는 언어 모델에 따라 고유한 숫자(token ID)를 가지고 있다.
    토크나이저는 각 단어를 미리 학습한 단어사전에 따라 변환한다. """

# 문장 -> 숫자 과정 1) 토큰화
token_ids = tokenizer.convert_tokens_to_ids(tokens)
print(token_ids)



""" 3. 숫자를 더 깊이 있는 정보로 변환하는 임베딩.
    임베딩 embedding: 단어나 문장을 숫자로 변환한 후 벡터공간에 배치하는 과정.
    즉, 단어를 벡터로 바꾸어 '좌표(위치)'를 부여하는 과정. """



# ----------------------------------------------------------------------- RNN 모델

""" LSTM: Long Short-Term Memory, 메모장을 가진 뇌.
    STM: Short-Term Memory, 단기기억.
    LTM: Long-Term Memory, 장기기억. """

# 1. 기억할 내용 선별하기.
# 2. 새로운 정보 업데이트하기.
# 3. 필요할 때 기억 까내기.



""" GRU: Gated Recurrent Unit, 가벼운 메모장.
    LSTM 와 비슷한 기능을 하지만 단순한 구조로 더 빠르게 동작하는 모델. """

# 하지만 두 모델 모두 RNN 기반의 구조적 한계를 벗어나지 못함.
# 입력된 정보를 효과적으로 기억하는데 집중한 모델이지만, 번역 같은 새로운 문장을 만드는 작업에는 안어울림.



""" Seq2Seq(시퀀스 투 시퀀스): 통역사의 귀와 입.
    입력된 문장을 요약하고 새로운 문장으로 변환하는 모델. """

# 듣고 이해하기(인코더: Encoder)
# 새로운 언어로 말하기(디코더: Decoder)

## 터미널 명령어 - 하드웨어 가상화 지원/미지원 확인 하기
```sysctl kern.hv_support```  
-> 결과가 1 일 경우 지원, 결과가 0일 경우 미지원이라는 뜻.  

#### ```sysctl``` : 운영체제 커널의 상태와 설정값을 조회하거나 변경하는 명령어.
```sysctl``` [옵션] [항목명]  
| 옵션 명령어 | 의미 |
| --- | --- |
| ```kern``` | 커널 관련 정보   
| ```hw``` | 하드웨어 관련 정보 |  
| ```vm``` | 가상 메모리 관련 정보 |  
| ```net``` | 네크워크 관련 정보 |  
| ```machdep``` | 하드웨어 아키텍처 관련 정보 |  

---

### 사용 예시
CPU 전체 논리 코어 수  
```sysctl hw.ncpu```

CPU 물리 코어 수  
```sysctl hw.physicalcpu```

CPU 모델명  
```sysctl machdep.cpu.brand_string```

RAM 용량 (바이트 단위)  
```sysctl hw.memsize```

하드웨어 가상화 지원 여부  
```sysctl kern.hv_support```

커널 및 운영체제 정보  
```sysctl kern.version```

가상 메모리 스왑 사용량  
```sysctl vm.swapusage```

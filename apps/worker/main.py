from .orchestrator import PipelineOrchestrator

def main():
    p = PipelineOrchestrator()
    # 演示：QQQ 与 AAPL 走一遍流水线（QQQ会跑专属策略）
    p.run_once("us", "QQQ")
    p.run_once("us", "AAPL")

if __name__ == "__main__":
    main()

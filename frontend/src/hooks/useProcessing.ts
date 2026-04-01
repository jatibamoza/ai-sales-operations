import { useState } from 'react';
import type { ProcessingResult, ProcessAllResponse } from '../types/ai-results';
import { processLead, processAll } from '../api/processing';

export function useProcessing(onComplete?: () => void) {
  const [processing, setProcessing] = useState(false);
  const [result, setResult] = useState<ProcessAllResponse | ProcessingResult | null>(null);
  const [error, setError] = useState<string | null>(null);

  const runProcessAll = async () => {
    try {
      setProcessing(true);
      setError(null);
      const res = await processAll();
      setResult(res);
      onComplete?.();
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Processing failed');
    } finally {
      setProcessing(false);
    }
  };

  const runProcessLead = async (leadId: string) => {
    try {
      setProcessing(true);
      setError(null);
      const res = await processLead(leadId);
      setResult(res);
      onComplete?.();
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Processing failed');
    } finally {
      setProcessing(false);
    }
  };

  return { processing, result, error, runProcessAll, runProcessLead };
}

export interface IntelligenceResult {
  priority: string;
  priority_reasoning: string;
  budget_estimate: string | null;
  urgency: string;
  insights: string[];
  flags: string[];
  recommended_actions: string[];
  cross_references: string[];
}

export interface MatchResult {
  listing_id: string;
  listing_name: string;
  score: number;
  reasoning: string;
}

export interface RoutingResult {
  agent_id: string;
  agent_name: string;
  reasoning: string;
  confidence: number;
}

export interface ProcessingResult {
  lead_id: string;
  status: string;
  intelligence: IntelligenceResult | null;
  matches: MatchResult[];
  routing: RoutingResult | null;
  error: string | null;
  processed_at: string | null;
}

export interface ProcessAllResponse {
  total: number;
  completed: number;
  errors: number;
  results: ProcessingResult[];
}

export type ProcessingStatus = Record<string, string>;

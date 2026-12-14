// REQ-001, REQ-002
export function book(sessionId: number, memberId: number): boolean {
  return sessionId > 0 && memberId > 0;
}

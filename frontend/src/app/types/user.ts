// frontend/src/types/user.ts
export type Language = 'en' | 'lg' | 'ny' | 'ac';

export interface UserProfile {
  id: string;
  username: string;
  preferred_language: Language;
  is_student: boolean;
}
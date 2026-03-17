export interface Topic {
  id: string;
  name: string;
  isManual?: boolean;
}

export interface Subject {
  id: string;
  name: string;
  color: string; // Tailwind color class prefix (e.g., 'red', 'blue')
  topics: Topic[];
  isManual?: boolean;
}

export enum ReviewStatus {
  PENDING = 'PENDING',
  COMPLETED = 'COMPLETED',
  MISSED = 'MISSED',
}

export interface ReviewSession {
  id: string;
  topicId: string;
  subjectId: string;
  scheduledDate: string; // ISO Date string YYYY-MM-DD
  completedDate?: string;
  status: ReviewStatus;
  repetitionNumber: number; // 1, 2, 3, 4, 5
}

export interface StudyLog {
  id: string;
  topicId: string;
  subjectId: string;
  dateStudied: string; // ISO Date string YYYY-MM-DD
}

export interface AppData {
  subjects: Subject[];
  logs: StudyLog[];
  reviews: ReviewSession[];
  deletedSubjectIds?: string[];
  deletedTopicIds?: string[];
  syncCode?: string;
}

export const REPETITION_INTERVALS = [1, 3, 7, 15, 30]; // Days after initial study
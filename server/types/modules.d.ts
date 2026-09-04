declare module 'papaparse' {
  export interface ParseMeta {
    fields?: string[];
    [key: string]: any;
  }
  export interface ParseResult<T> {
    data: T[];
    errors: any[];
    meta: ParseMeta;
  }
  export interface ParseConfig {
    header?: boolean;
    skipEmptyLines?: boolean | 'greedy';
    preview?: number;
    dynamicTyping?: boolean;
    [key: string]: any;
  }
  export function parse<T = any>(input: any, config?: ParseConfig): ParseResult<T>;
  const Papa: {
    parse<T = any>(input: any, config?: ParseConfig): ParseResult<T>;
    [key: string]: any;
  };
  export default Papa;
}

declare module 'xlsx' {
  export interface WorkBook {
    SheetNames: string[];
    Sheets: { [sheet: string]: any };
  }
  export function read(data: any, opts?: any): WorkBook;
  export const utils: {
    sheet_to_json<T = any>(worksheet: any, opts?: any): T[];
    [key: string]: any;
  };
}

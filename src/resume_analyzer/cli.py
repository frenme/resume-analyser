import argparse
import json
import sys
from pathlib import Path
from .core.analyzer import ResumeAnalyzer
from .core.models import JobDescription


def print_analysis_result(result):
    print("\n" + "="*50)
    print("RESUME ANALYSIS RESULTS")
    print("="*50)
    
    print(f"\nOverall Rating: {result.overall_rating}")
    print(f"Job Match Score: {result.job_match_score:.2%}")
    
    print(f"\nSkills Found ({len(result.resume.skills)}):")
    for skill in result.resume.skills:
        print(f"  • {skill}")
    
    print(f"\nExperience: {result.resume.experience_years} years")
    
    if result.skills_match:
        print(f"\nSkills Match:")
        for skill, matched in result.skills_match.items():
            status = "✓" if matched else "✗"
            print(f"  {status} {skill}")
    
    if result.missing_skills:
        print(f"\nMissing Skills:")
        for skill in result.missing_skills:
            print(f"  • {skill}")
    
    if result.recommendations:
        print(f"\nRecommendations:")
        for i, rec in enumerate(result.recommendations, 1):
            print(f"  {i}. {rec}")
    
    if result.resume.contact_info.get('emails'):
        print(f"\nContact Info:")
        print(f"  Emails: {', '.join(result.resume.contact_info['emails'])}")
    
    print("\n" + "="*50)


def main():
    parser = argparse.ArgumentParser(description='Analyze PDF resume quality and job relevance')
    
    parser.add_argument('pdf_path', help='Path to PDF resume file')
    parser.add_argument('--job-title', help='Job title for comparison')
    parser.add_argument('--job-description', help='Job description text or file path')
    parser.add_argument('--required-skills', nargs='+', help='Required skills (space separated)')
    parser.add_argument('--experience-required', type=int, default=0, help='Required years of experience')
    parser.add_argument('--output', '-o', help='Output file path (JSON format)')
    parser.add_argument('--verbose', '-v', action='store_true', help='Verbose output')
    
    args = parser.parse_args()
    
    if not Path(args.pdf_path).exists():
        print(f"Error: PDF file not found: {args.pdf_path}")
        sys.exit(1)
    
    analyzer = ResumeAnalyzer()
    
    job_description = None
    if args.job_title or args.job_description:
        job_desc_text = ""
        
        if args.job_description:
            if Path(args.job_description).exists():
                with open(args.job_description, 'r', encoding='utf-8') as f:
                    job_desc_text = f.read()
            else:
                job_desc_text = args.job_description
        
        job_description = JobDescription(
            title=args.job_title or "Job Position",
            description=job_desc_text,
            required_skills=args.required_skills or [],
            experience_required=args.experience_required
        )
    
    try:
        result = analyzer.analyze_resume(args.pdf_path, job_description)
        
        if not result:
            print("Error: Could not analyze the resume. Please check the PDF file.")
            sys.exit(1)
        
        if args.output:
            output_data = {
                'overall_rating': result.overall_rating,
                'job_match_score': result.job_match_score,
                'skills_found': result.resume.skills,
                'experience_years': result.resume.experience_years,
                'skills_match': result.skills_match,
                'missing_skills': result.missing_skills,
                'recommendations': result.recommendations,
                'contact_info': result.resume.contact_info
            }
            
            with open(args.output, 'w', encoding='utf-8') as f:
                json.dump(output_data, f, indent=2, ensure_ascii=False)
            
            print(f"Results saved to: {args.output}")
        
        if not args.output or args.verbose:
            print_analysis_result(result)
    
    except Exception as e:
        print(f"Error analyzing resume: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()
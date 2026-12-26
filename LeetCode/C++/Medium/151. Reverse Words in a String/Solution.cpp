class Solution {
public:
    string reverseWords(string s) {

  string word;
  stringstream ss(s);
  
  vector<string>v;
  while( ss >> word ){
      v.push_back(word);
  }
  
  string target = "";
  for(int i=v.size()-1; i>=0; i--){
      if( i == 0 ){
        target += v[i];
      }else{
          target += v[i] + " ";
      }
  }
  
 return target;
    }
};
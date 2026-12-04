package org.w3.testcity;
import android.app.Activity;
import android.os.Bundle;
import android.graphics.Color;
import android.content.Intent;
import android.net.Uri;
import android.webkit.*;
import android.widget.*;
import android.view.*;
public class MainActivity extends Activity {
 private WebView web;
 private TextView status;
 private static final String BASE="http://127.0.0.1:8790";
 private boolean local(Uri u){return "http".equals(u.getScheme()) && "127.0.0.1".equals(u.getHost()) && u.getPort()==8790;}
 @Override public void onCreate(Bundle state){
 super.onCreate(state);
 LinearLayout root=new LinearLayout(this); root.setOrientation(1); root.setBackgroundColor(Color.rgb(16,25,35));
 root.setOnApplyWindowInsetsListener((v,i)->{v.setPadding(i.getSystemWindowInsetLeft(),i.getSystemWindowInsetTop(),i.getSystemWindowInsetRight(),i.getSystemWindowInsetBottom());return i;});
 LinearLayout bar=new LinearLayout(this);
 String[] labels={"เมือง","รีโป้","โหลดใหม่"};
 for(int n=0;n<labels.length;n++){final int k=n;Button b=new Button(this);b.setText(labels[n]);bar.addView(b,new LinearLayout.LayoutParams(0,-2,1));b.setOnClickListener(v->{if(k==2)web.reload();else web.loadUrl(BASE+(k==0?"/index.html":"/repository.html"));});}
 root.addView(bar);status=new TextView(this);status.setTextColor(Color.WHITE);status.setPadding(12,8,12,8);root.addView(status);
 web=new WebView(this);root.addView(web,new LinearLayout.LayoutParams(-1,0,1));setContentView(root);
 WebSettings s=web.getSettings();s.setJavaScriptEnabled(true);s.setAllowFileAccess(false);s.setAllowContentAccess(false);s.setMixedContentMode(WebSettings.MIXED_CONTENT_NEVER_ALLOW);s.setSupportMultipleWindows(false);
 web.setWebViewClient(new WebViewClient(){
 @Override public boolean shouldOverrideUrlLoading(WebView v,WebResourceRequest r){Uri u=r.getUrl();if(local(u))return false;if(r.isForMainFrame()&&"https".equals(u.getScheme())&&("github.com".equals(u.getHost())||"airtable.com".equals(u.getHost()))){try{startActivity(new Intent(Intent.ACTION_VIEW,u));}catch(Exception e){status.setText("No browser available");}}return true;}
 @Override public WebResourceResponse shouldInterceptRequest(WebView v,WebResourceRequest r){if(local(r.getUrl()))return null;return new WebResourceResponse("text/plain","UTF-8",new java.io.ByteArrayInputStream(new byte[0]));}
 @Override public void onPageStarted(WebView v,String url,android.graphics.Bitmap b){status.setText("HBISOCITY · Local");}
 @Override public void onReceivedError(WebView v,WebResourceRequest r,WebResourceError e){if(r.isForMainFrame())status.setText("เปิด Termux: python HBISOCITY/Testcity/serve.py --port 8790 แล้วกดโหลดใหม่");}
 });web.loadUrl(BASE+"/index.html");
 }
 @Override public void onBackPressed(){if(web.canGoBack())web.goBack();else super.onBackPressed();}
 @Override protected void onDestroy(){web.destroy();super.onDestroy();}
}
